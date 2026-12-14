# SCRUM-24 · GENESIS-35 working register

Open [the searchable register](genesis-35.html) directly in a browser. This local candidate covers the 35 papers in the Founder-approved **27 November 2026** working baseline. The corresponding [JSON](genesis-35.json) supplies the same records for EPISTEME. No server or model is needed.

For example, choose **Software testing**, **2024**, and **Cited in charter review**. Open **RP-007 · SWE-bench** to see its source, extraction targets and the citation used for charter question 5. “Show first” takes the first N matching papers in the frozen order.

## What the records establish

- All 35 RP IDs, display labels and their order matched PDF pages 7–9 of EPISTEME Architecture Review v0.1. Each has its original extraction targets, the recovered register label and year, and the publication link reconciled for SCRUM-36. The 24 November member list is still missing.
- The importer identified 33 entries with a DOI, arXiv, publisher or repository identifier in the supplied references. RP-009 and RP-010 have an author/project publication link only. The search includes both forms of the paper label. RP-004 retains the recorded full-text access limitation.
- 20 papers are directly cited in the ten charter findings. The remaining 15 have no citation in those findings. There are 21 paper-to-question links because EvalPlus appears under two questions. Two charter questions use evidence outside GENESIS-35. Selecting a citation opens the source used in that question.
- The six navigation topics are editorial and may overlap. The baseline supplies the extraction targets. Whole-paper review remains unknown for all 35. The evidence supplies no approved capability contribution for any paper, so all roles are unclassified. The [contribution policy](../governance/CONTRIBUTION-CLASSIFICATION.md) explains how capability roles and differentiation should be recorded.
- The three evidence-file SHA-256 digests are stored in the JSON. The publisher links reflect the recorded SCRUM-36 checks. This offline build made no new publisher requests.

## Reproduce and check

From the research checkout on the Mac, run the following. The comparison reads the saved JSON and fails on any byte difference.

```sh
set -o pipefail
python3 -B scripts/reconcile_genesis.py \
  --pdf "$HOME/Downloads/EPISTEME_Architecture_Review_v0.1.pdf" \
  --crosswalk ../uacee-core/docs/SCRUM-36-LITERATURE-REVIEW-AND-GENESIS-35.md \
  --charter ../uacee-core/docs/SCRUM-36-CHARTER-CRITICAL-REVIEW.md \
  | cmp - library/genesis-35.json
python3 -B scripts/render_register.py
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

The PDF extraction uses macOS PDFKit. Viewing the result is portable. The real-browser smoke check uses Node and Playwright with Chromium. Run `node tests/register.browser.cjs` where Playwright is installed, or set `CHROME_CHANNEL=chrome` to use an installed Chrome. The check covers query, combined filters, citation/role boundaries, Top N ordering, opening a source record, mobile overflow and offline operation.

Human review of the register is outstanding. [Research roadmap](../ROADMAP.md)

## First passage-linked finding

Open RP-016 in the register and select [the private review](findings/RF-016-001.html). Revision 1 links a partial-oracle methodology finding to paragraph 2 of section 5.2 on printed page 515. The local PDF came from the COINSE copy linked in the packet. The register points to the corresponding UCL bibliographic record. The example about swapping operands was prepared by UACEE.

The [offline receipt](findings/RF-016-001.check.json) pins the candidate, the PDF, the short transcription and the EPISTEME implementation. With source permission unknown, the actual inventory CLI withheld the observation. The standalone schema check exercised the methodology fields independently. The candidate awaits scientific review and has no CHRONOS admission.

To reproduce on this Mac, from the research checkout:

```sh
set -o pipefail
/usr/bin/python3 -B scripts/check_rp016.py \
  --pdf "$HOME/Downloads/Barr2015qd.pdf" \
  --atlas "$HOME/Downloads/EPISTEME-Evidence-Atlas-v0.3" \
  | cmp - library/findings/RF-016-001.check.json
/usr/bin/python3 -B scripts/render_rp016.py
```

The [operand-swap pilot](../experiments/operand-swaps/README.md) applies the proposed method to two arithmetic pairs. Its scorer has been checked using constructed responses.
