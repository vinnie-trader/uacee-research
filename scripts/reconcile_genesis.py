"""Build the SCRUM-24 working register from the three existing evidence files on a Mac."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit

PDF_HASH = "a914d8d5a3dbef316bd8a895172fc4f7ad57348108c2ff73bc551b844b8a3819"
IDS = [f"RP-{n:03}" for n in range(1, 36)]
# Navigation labels chosen for SCRUM-24. The original routing text is kept verbatim.
TOPICS = {
    "Benchmark design": [1, 2, 3, 4, 8, 22, 23, 27, 28, 35],
    "Software testing": [4, 5, 6, 7, 8, 9, 15, 16, 17, 19, 20, 25, 32],
    "Statistics and measurement": [3, 10, 11, 12, 18, 24, 28],
    "Runtime and efficiency": [14, 21, 26],
    "Agent evaluation": [15, 21, 29, 30, 31, 33, 34],
    "Security and operational risk": [13, 30, 33, 35],
}

PDF_READER = """
ObjC.import('PDFKit');
function run(argv) {
    const doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
    return JSON.stringify([6,7,8].map(i => ObjC.unwrap(doc.pageAtIndex(i).string)));
}
"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def citation_key(url):
    """Resolve alternate abstract, full-text and version URLs used by the charter."""
    parsed = urlsplit(url)
    host, path = parsed.netloc.lower(), parsed.path.rstrip("/")
    if parsed.scheme != "https" or not host:
        raise ValueError(f"Unexpected source link {url}")
    if host == "arxiv.org":
        match = re.fullmatch(r"/(?:abs|html|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?", path)
        if not match:
            raise ValueError(f"Unrecognised arXiv reference {url}")
        return "arXiv:" + match[1]
    if host == "aclanthology.org":
        return "ACL:" + path[1:].removesuffix(".pdf")
    if host == "doi.org":
        return "doi:" + path[1:].lower()
    if host == "link.springer.com" and path.startswith("/article/10."):
        return "doi:" + path.removeprefix("/article/").lower()
    if host == "academic.oup.com" and "/doi/" in path:
        return "doi:" + path.split("/doi/", 1)[1].rsplit("/", 1)[0].lower()
    if host in {"papers.neurips.cc", "proceedings.neurips.cc", "proceedings.iclr.cc"}:
        match = re.search(r"/([a-f0-9]{32})-", path)
        if match:
            return ("ICLR:" if host.endswith("iclr.cc") else "NeurIPS:") + match[1]
    if host == "discovery.ucl.ac.uk":
        return "UCL:" + path.split("/")[3]
    if host == "proceedings.mlr.press":
        return "PMLR:" + path[1:].removesuffix(".html")
    return host + path


def routing_rows(pages):
    rows = {}
    for page_num, page in enumerate(pages, 7):
        body = page.split("Assignments are hypotheses", 1)[0]
        for number, content in re.findall(r"^(\d{3}) (.*?)(?=^\d{3} |\Z)", body, re.M | re.S):
            paper_id = "RP-" + number
            if paper_id in rows:
                raise ValueError(f"Duplicate routing row {paper_id}")
            rows[paper_id] = (page_num, " ".join(content.split()))
    if list(rows) != IDS:
        raise ValueError("PDF membership or order differs from the 35-paper working baseline")
    return rows


def read_charter(text):
    questions = {}
    for number, title, evidence in re.findall(r"^\| \*\*(\d+)\. (.*?)\*\* \| ([^|]*)\|", text, re.M):
        if int(number) in questions:
            raise ValueError(f"Duplicate charter question {number}")
        questions[int(number)] = (title, re.findall(r"\]\((https://[^)]+)\)", evidence))
    if list(questions) != list(range(1, 11)):
        raise ValueError("Expected all ten numbered charter findings")
    return questions


def reconcile(pages, crosswalk, charter):
    routing = routing_rows(pages)
    questions = read_charter(charter)
    records, seen_keys = [], set()
    for line in crosswalk.splitlines():
        if not line.startswith("| RP-"):
            continue
        paper_id, label, title, year, reference = [cell.strip() for cell in line.strip("|").split("|")]
        page, route = routing[paper_id]
        if not route.startswith(label + " "):
            raise ValueError(f"Conflicting source label for {paper_id}")
        targets, sep, rest = route[len(label) + 1:].partition(" P")
        match = re.fullmatch(r"([234](?: P[234])*) \| (.+)", rest)
        link = re.fullmatch(r"\[Publication record\]\((https://[^)]+)\)(?: · (.+))?", reference)
        if not sep or not match or not link:
            raise ValueError(f"Malformed routing or citation for {paper_id}")
        source = link[1]
        keys = {citation_key(source)}
        # PDFKit wraps long URLs at the edge of printed cells.
        pdf_ref = match[2].replace(" ", "")
        if re.match(r"^[\w.-]+\.(org|com|cc|uk|press)/", pdf_ref):
            keys.add(citation_key("https://" + pdf_ref))
        if keys & seen_keys:
            raise ValueError(f"Duplicate source identity at {paper_id}")
        seen_keys.update(keys)
        cited = []
        for number, (question, links) in questions.items():
            citations = [url for url in links if citation_key(url) in keys]
            if citations:
                cited.append({"question": number, "title": question, "citations": citations})
        subjects = [topic for topic, members in TOPICS.items() if int(paper_id[-3:]) in members]
        if not subjects:
            raise ValueError(f"Missing navigation topic for {paper_id}")
        records.append({
            "id": paper_id, "baselineLabel": label, "registerLabel": title, "registerYear": int(year),
            "sourceUrl": source, "sourceIdentifiers": sorted(k for k in keys if ":" in k),
            "sourceNote": link[2], "routingPage": page, "extractionTargets": targets,
            "topics": subjects, "reviewState": "metadata-verified", "charterCitations": cited,
            "wholePaperReview": "unknown", "contributionRole": "unclassified",
            "differentiationStatus": "unknown",
        })
    if [p["id"] for p in records] != IDS:
        raise ValueError("Crosswalk membership or order differs from the 35-paper working baseline")
    return records


def main():
    args = argparse.ArgumentParser(description=__doc__)
    for name in ("pdf", "crosswalk", "charter"):
        args.add_argument("--" + name, type=Path, required=True)
    args = args.parse_args()
    if digest(args.pdf) != PDF_HASH:
        raise ValueError("Baseline PDF digest differs from the Founder-approved working copy")
    pages = json.loads(subprocess.check_output(
        ["/usr/bin/osascript", "-l", "JavaScript", "-", str(args.pdf.resolve())],
        input=PDF_READER, text=True))
    records = reconcile(pages, args.crosswalk.read_text(), args.charter.read_text())
    payload = {
        "baselineDate": "2026-11-27", "original2026-11-24": "missing", "status": "candidate",
        "sources": {p.name: digest(p) for p in (args.pdf, args.crosswalk, args.charter)},
        "papers": records,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
