# uacee-research
UACEE Research &amp; Intelligence Lab — Research-led AI Quality Engineering, Evaluation Science and Model Replacement Assurance.

[Open the GENESIS-35 paper register](library/genesis-35.html) · [Scope, evidence and reproduction](library/README.md) · [Open the GENESIS-35 Lineage Explorer (108 Cases)](library/genesis-35-lineage.html) · [Download Lineage PDF](library/genesis-35-lineage.pdf)

## GENESIS-35 Unified Question Bank v1.0 (`v2.0.0`)
All **35 foundational papers (`RP-001`–`RP-035`)** across **6 official research topics** are compiled into a single deterministic, oracle-backed benchmark bank ([library/genesis-35-question-bank.json](library/genesis-35-question-bank.json) — **108 verified cases**: 98 GENESIS-35 + 10 classified original UACEE Core cases):

| Tier | Suite (`uacee-core` v2 Plan) | Cases | Purpose |
|---|---|---:|---|
| **Tier 1 — Smoke / Core** | [uacee-core-10-classified-v2.json](library/suites/uacee-core-10-classified-v2.json) | 10 | Continuity baseline with original 10-case coding/JSON/reasoning suite |
| **Tier 2 — Fast Screen** | [genesis-35-fast-screen-v2.json](library/suites/genesis-35-fast-screen-v2.json) | 24 | 4 stratified cases per GENESIS-35 topic for rapid local/cloud screening |
| **Tier 3 — Deep Certification** | [genesis-35-v1-unified-108.json](library/suites/genesis-35-v1-unified-108.json) | 108 | Full 35-paper, 6-pillar release-gate certification |

Rebuild and verify all 108 deterministic oracles locally:
```bash
python3 scripts/build_genesis_bank.py
python3 -m unittest tests/test_genesis_bank.py -v
python3 scripts/render_genesis_lineage.py
```

## Archived RP-016 Experiment Register
[Open the experiment register](experiments/index.html) to inspect the RP-016 live results, compare GGUF and MLX measurements, and trace them to the signed run. The page opens locally. Its evidence links use the adjacent `uacee-core-rp016` checkout.

For this review, check out the Core branch [codex/rp016-runner-review](https://github.com/vinnie-trader/uacee-core/tree/codex/rp016-runner-review) in a sibling directory named `uacee-core-rp016`. Open `experiments/index.html` locally. To rebuild from the retained report exports, run `python3 -B scripts/render_experiment_register.py --review-copy`. The default command requires the original Mac archive for verification.
