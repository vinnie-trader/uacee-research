"""Render the private finding review from its checked revision."""
import hashlib
from html import escape
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / "library/findings"


def render():
    raw = (FOLDER / "RF-016-001.json").read_bytes()
    record = json.loads(raw)
    receipt = json.loads((FOLDER / "RF-016-001.check.json").read_text())
    if receipt["findingSha256"] != hashlib.sha256(raw).hexdigest() or receipt["status"] != "PASS":
        raise ValueError("Recheck the finding before rendering this revision")
    src, method, application = record["source"], record["finding"], record["application"]
    esc = escape
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>RP-016 · Partial test oracles</title>
<style>
body{{max-width:52rem;margin:auto;padding:clamp(1rem,4vw,3rem);font:17px/1.55 -apple-system,BlinkMacSystemFont,sans-serif;color:#172f30;background:#f8f9f5}}
main{{border-top:4px solid #166e66}}h1{{font:500 clamp(2rem,5vw,3rem)/1.1 Georgia,serif;margin:.5em 0}}
h2{{font-size:1.15rem;margin:1.5em 0 .3em}}p{{margin:.45em 0}}a{{color:#115f58}}a:focus-visible{{outline:3px solid #a85100}}
footer{{border-top:1px solid #b9c8c0;margin-top:2rem;padding-top:1rem}}.meta{{font-size:.9rem;color:#3b5551}}
</style><main><p class="meta">EPISTEME private review · {esc(record['id'])} · Revision {record['revision']}</p>
<h1>What an arithmetic consistency check can tell us</h1>
<p><strong>Candidate · pending human review</strong></p>
<h2>What the paper supports</h2><p>{esc(method['statement'])} {esc(method['limitations'])}</p>
<p>{esc(method['evidenceType'])}</p>
<p><cite>{esc(src['title'])}</cite>, Barr et al., {src['year']}. Section {esc(src['section'])}, paragraph {src['paragraph']}, printed page {src['printedPage']}.
<a href="{esc(src['consultedPdf'])}#page={src['pdfPage']}">Read PDF page {src['pdfPage']}</a>.</p>
<h2>Proposed use in UACEE</h2><p>{esc(application['use'])}</p>
<p><strong>Constructed example.</strong> {esc(application['illustration'])}</p>
<h2>Handoff check</h2>
<p>EPISTEME v1.2 validated the partial-oracle methodology record and preserved the authors’ attribution. It rejected a numeric stand-in. Source redistribution permission is unknown, so the inventory exported zero observations. CHRONOS admission has not been requested.</p>
<h2>For the reviewer</h2><p>Compare the paraphrase with the cited paragraph. Decide whether it supports using swapped operands as a consistency check and whether the worked example makes the limit clear. Record any decision against revision {record['revision']}.</p>
<footer><a href="RF-016-001.json">Candidate JSON</a> · <a href="RF-016-001.check.json">Verification receipt</a> · <a href="../genesis-35.html">Paper register</a></footer></main></html>
"""


if __name__ == "__main__":
    (FOLDER / "RF-016-001.html").write_text(render())
