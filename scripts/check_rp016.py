"""Verify the private RP-016 candidate using the saved PDF and EPISTEME v1.2."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FINDING = ROOT / "library/findings/RF-016-001.json"
REGISTER = ROOT / "library/genesis-35.json"
PROJECTOR = {
    "inventory.py": "71f5bfe7e05aaed1a92cfacc12aa61ea614d80aad00f7ed408c9c0c34858d776",
    "paper_schema.py": "5f03e3ac8e01275dba530c0efe6236420444da75e911b3d3d7648230f19534c0"
}
PDF_READER = """
ObjC.import("PDFKit");
function run(argv) {
  const doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
  return JSON.stringify([0, Number(argv[1])-1].map(i => ObjC.unwrap(doc.pageAtIndex(i).string)));
}
"""


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(pdf, atlas):
    record = json.loads(FINDING.read_text())
    src, method, review = record["source"], record["finding"], record["review"]
    matches = [p for p in json.loads(REGISTER.read_text())["papers"] if p["id"] == src["workId"]]
    require(len(matches) == 1 and matches[0]["sourceUrl"] == src["registerUrl"] and
            matches[0]["registerLabel"] == src["title"], "Register identity mismatch")
    require(sha(pdf) == src["pdfSha256"], "Consulted PDF digest mismatch")
    first, page = json.loads(subprocess.check_output(
        ["/usr/bin/osascript", "-l", "JavaScript", "-", str(pdf.resolve()), str(src["pdfPage"])],
        input=PDF_READER, text=True))
    require(src["doi"] in first and all(author in first for author in src["authors"]), "Publication mismatch")
    require(str(src["printedPage"]) in page.splitlines(), "Printed page mismatch")
    require(src["section"] in page and src["paragraph"] == 2, "Section or paragraph mismatch")
    section = page.split(src["section"], 1)[1]
    section = " ".join(re.sub(r"-\n(?=[a-z])", "", section).split())
    paragraph = section.partition("Metamorphic testing is a process")[2].partition("Metamorphic relations differ")[0]
    require(paragraph.count(src["anchor"]) == 1, "Missing or ambiguous passage anchor")

    for filename, expected in PROJECTOR.items():
        require(sha(atlas / filename) == expected, "EPISTEME build differs: " + filename)
    sys.path.insert(0, str(atlas.resolve()))
    from paper_schema import citation, methodology

    topic = "Independent correctness"
    pin = [src["workId"], src["pdfSha256"], "section-5.2-anchor"]
    locator = f'{src["section"]}, paragraph {src["paragraph"]}, printed p. {src["printedPage"]} (PDF p. {src["pdfPage"]})'
    anchor_sha = hashlib.sha256(src["anchor"].encode("utf-8")).hexdigest()
    source = dict(zip(("work", "version", "representation"), pin),
                  digest="sha256:" + anchor_sha, digest_target="transcription bytes",
                  citation={"authors": src["authors"], "title": src["title"], "venue": src["venue"],
                            "year": src["year"], "url": src["consultedPdf"], "locator": locator})
    obs = {"topic": topic, "source": pin, "type": method["type"], "locator": locator,
           "attribution": ", ".join(src["authors"]), "statement": method["statement"],
           "checking_scope": method["checkingScope"], "limitations": method["limitations"],
           "extraction": "manual transcription", "verification": "checked against supplied transcription",
           "relevance": record["application"]["use"]}
    citation(source)
    checked = methodology(obs)
    require(checked["checking_scope"] == "partial" and checked["attribution"] == obs["attribution"],
            "Oracle scope or attribution changed")
    try:
        methodology(dict(obs, value=1, unit="pass"))
    except ValueError:
        pass
    else:
        raise ValueError("A made-up numeric field passed the methodology contract")

    require(review["redistributionPermission"] == "unknown" and review["decision"] == "pending human review"
            and review["chronosAdmission"] == "not submitted" and review["reviewer"] is None,
            "This check only applies to the pending private candidate")
    with tempfile.TemporaryDirectory() as directory:
        input_path, access_path = (Path(directory) / name for name in ("input.json", "access.json"))
        input_path.write_text(json.dumps({"schema_version": "1.2", "sources": [source],
                                         "observations": [obs], "references": []}))
        # The public topic is visible; there is no permission entry for the source revision.
        access_path.write_text(json.dumps({"topic_labels": {topic: "permitted"}}))
        output = json.loads(subprocess.check_output(
            [sys.executable, "-B", str(atlas / "inventory.py"), str(input_path), str(access_path)], text=True))
    require(output["blocked"] == [{"topic": topic, "permission": "unknown"}] and
            output["observations"] == {} and output["sources"] == [] and output["topics"] == {topic: []} and
            output["admission"] == review["decision"] and output["status"] == "candidate" and
            output["replication"] == review["replication"], "Unexpected inventory projection")
    return {"status": "PASS", "findingId": record["id"], "revision": record["revision"],
            "findingSha256": sha(FINDING), "registerSha256": sha(REGISTER), "pdfSha256": sha(pdf),
            "locator": locator, "anchorUtf8Sha256": anchor_sha, "epistemeFilesSha256": PROJECTOR,
            "methodologySchema": "accepted partial scope and preserved attribution",
            "numericStandIn": "rejected", "inventoryProjection": output, "chronosAdmission": review["chronosAdmission"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--atlas", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(verify(args.pdf, args.atlas), ensure_ascii=False, indent=2))
