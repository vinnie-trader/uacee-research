"""Build the local experiment register from the saved RP-016 results."""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path
from statistics import median
from string import Template

ROOT = Path(__file__).resolve().parents[1]
CORE_LINK = "../../uacee-core-rp016/output/"
PREP = "evidence/rp016-preparation/"
ARCHIVE = PREP + "run-archive/"


REVIEW_DIGESTS = {
    "benchmark-scores.json": "dedb2500674fd7d15c7c63608de762b62e7d0166bd181541297f0d00e94fc444",
    "verified-readback.json": "0c8c10a41e5cd13ce618a8b80785c3e8971c42a7daf9f052677570a560689d95",
    "pause-check.json": "65dec5c5e5661758edd736dd5d5f62e34ac3944a32ca3a1caa478510d9d2c0c5",
}


def render(review_copy=False):
    output = ROOT.parent / "uacee-core-rp016" / "output"

    def read(name):
        return json.loads((output / name).read_bytes())

    scores = read(ARCHIVE + "benchmark-scores.json")
    result = read(ARCHIVE + "verified-readback.json")
    if review_copy:
        for name, expected in REVIEW_DIGESTS.items():
            if hashlib.sha256((output / ARCHIVE / name).read_bytes()).hexdigest() != expected:
                raise ValueError(f"Review file differs from the retained export: {name}")
    else:
        consent = read(PREP + "founder-run-approval.json")
        pause = read(ARCHIVE + "pause-check.json")
        signed = output / ARCHIVE / "live-evidence.json"
        if not (result["status"] == "COMPLETE" and consent["exactRunApproved"] and consent["progress001ThisRunOnly"]
                and pause["inferencePaused"] and scores["runId"] == result["runId"] == consent["runId"] == pause["runId"]
                and scores["planSha256"] == result["planDigest"] == consent["planSha256"] == pause["planSha256"]
                and hashlib.sha256((output / PREP / "live-plan.json").read_bytes()).hexdigest() == scores["planSha256"]
                and hashlib.sha256(signed.read_bytes()).hexdigest() == scores["verifiedEvidenceSha256"]):
            raise ValueError("RP-016 signed evidence, approval and result must identify the same completed run")
    scheduled = json.loads((ROOT / "experiments/operand-swaps/pairs.json").read_text())["pairs"]
    fixtures = {p["case"]: p for p in scheduled}
    observations = {name: {} for name in ("GGUF", "MLX")}
    for row in result["rows"]:
        observations[row["backend"]][row["caseId"]] = row["elapsedMs"]
    cards, rows, bars = [], [], []
    for name, counts in scores["scores"].items():
        cards.append(f'<section class="card"><h3>{escape(name)}</h3><div class="stats">'
                     f'<span><b>{counts["exactlyCorrectAnswers"]}/{counts["scheduledAnswers"]}</b>exact answers</span>'
                     f'<span><b>{counts["consistentPairs"]}/{counts["comparablePairs"]}</b>consistent pairs</span></div></section>')
    for case_id in observations["GGUF"]:
        case, side = case_id.split(".")
        fixture = fixtures[case]
        expr = fixture[side].removeprefix("What is ").split("?")[0].replace("*", "×")
        cells = [expr, fixture["expected"]]
        for name in observations:
            reply = result["responses"][name][case][side]
            cells.append(f'{reply} / {observations[name][case_id]} ms')
        rows.append("<tr>" + "".join(f"<td>{escape(cell)}</td>" for cell in cells) + "</tr>")
    metrics = {}
    latency = {name: median(cases.values()) for name, cases in observations.items()}
    memory = {b["backend"]: b["peakBytes"] / 2**30 for b in result["blocks"]}
    for key, values, fmt, caption in [
        ("latency", latency, "{:g} ms", "Median of four requests per backend. Startup excluded."),
        ("memory", memory, "{:.2f} GiB", "Peak worker memory footprint during each backend block."),
    ]:
        metrics[key] = {"caption": caption, "backends": {
            name: {"label": fmt.format(value), "width": round(100 * value / max(values.values()), 2)}
            for name, value in values.items()}}
    for name, item in metrics["latency"]["backends"].items():
        bars.append(f'<div class="barrow" id="bar-{name}"><span>{name}</span><div class="track">'
                    f'<div class="fill {name.lower()}" style="width:{item["width"]}%"></div></div>'
                    f'<strong>{item["label"]}</strong></div>')
    files = {"pdf": "pdf/RP-016-Qwen-Operand-Swap-Run.pdf", "signed": ARCHIVE + "live-evidence.json",
             "scores": ARCHIVE + "benchmark-scores.json", "approval": PREP + "founder-run-approval.json",
             "plan": PREP + "live-plan.json", "pause": ARCHIVE + "pause-check.json"}
    if review_copy:
        for name in ("signed", "approval", "plan"):
            del files[name]
        archive_links = '<a href="' + CORE_LINK + PREP + 'RESULT.md">Verified run report</a>'
    else:
        archive_links = ' '.join(f'<a href="{CORE_LINK}{files[name]}">{title}</a>' for name, title in (
            ("signed", "Signed evidence"), ("approval", "Founder authorization"), ("plan", "Executable plan")))
    for path in files.values():
        if not (output / path).is_file():
            raise FileNotFoundError(output / path)
    template = Template(Path(__file__).with_name("experiment-register.template.html").read_text())
    return template.substitute(cards="".join(cards), rows="".join(rows), bars="".join(bars),
                               runid=escape(result["runId"]), chart=json.dumps(metrics), archive_links=archive_links,
                               **{name: CORE_LINK + path for name, path in files.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-copy", action="store_true", help="Build from the three hash-pinned repository exports")
    (ROOT / "experiments/index.html").write_text(render(parser.parse_args().review_copy))
