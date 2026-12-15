# Genesis — UACEE Research & Execution Roadmap (`v2.1.0`)
Updated 15 December 2026 | Completed Milestones (M1–M4) & Active Phase 3 (M5–M6)

## Active Delivery Roadmap (Locked)

| Milestone | Scope | Status | Target Delivery |
|---|---|---|---|
| **M1 — Lock & Ship `v2.0.0`** | Merge & tag `v2.0.0` on `uacee-core` and `uacee-research` `main` | **DONE** | 14 Dec 2026 |
| **M2 — Tier Ergonomics & Auto-Swap** | `uacee:tier1/2/3` shortcuts, Master Dashboard Runtime Provenance, hands-free `--auto-swap` (LM Studio + Ollama) | **DONE** | 14 Dec 2026 |
| **M3 — Live 6-Pillar Validation** | Tier 2 (24-case) local + cloud calibration; full Tier 3 (108-case) local baseline (`McNemar p = 0.0004`, `--auto-swap` verified) | **DONE** | 15 Dec 2026 |
| **M4 — Data-Driven Gate & Policy Tuning** | `maxOutputTokens: 2048` Goldilocks (confirmed +8.3pp on MLX), mandatory `zeroSecurityRegressions` gate, consolidated THANOS v2 UI, tagged `v2.1.0` | **DONE** | 15 Dec 2026 |
| **M5 — Fast, Zero-Duplication Runner** | Opt-in `--reuse-from` (SHA-256 verified + `REUSED BASELINE` audit badge), CLI arm overrides (`--to-model`, `--to-provider`, `--to-url`, `--repetitions`, `--max-tokens`), bounded `HTTP 429` `Retry-After` backoff | **DONE** | 15 Dec 2026 |
| **M6 — Scientific Moat (`RP-018` & `RP-024`)** | Optional **TOST Equivalence Gate** (`equivalenceMargin` in `stats.ts`) + **Repeatability Stability Rate** across `repetitions >= 2` | **PLANNED** | 15–16 Dec 2026 |

### Parking Lot (Deliberately Deferred Until After M6)
- Automated GitHub Actions cloud regression CI (deferred until paid CI endpoint or team)
- Local Web Control Panel / Studio UI (`localhost:4310`)
- Multi-file repository / containerized SWE-bench oracles

---

## Milestone 4 — Gate & Certification Policy (Draft Locked)
1. **Token Budget ("2048 Goldilocks"):** Set `maxOutputTokens: 2048` (with `timeoutMs: 120000`) as the default for all GENESIS-35 suites — eliminates artificial `UNGRADED` cutoffs on thinking models (`qwen3.5-4b-mlx`) inside `loaded_context_length: 8192` with ~0 RAM overhead and 0 ms cost on fast non-thinking models (`qwen2.5-coder:7b`), while still catching runaway loops.
2. **Non-Compensatory Security Gate:** Any regression in `Security and operational risk` (prompt injection, SQLi/path-traversal/XSS-safe code, secret redaction, human-authority gating) triggers an automatic **`NO_GO`** regardless of overall accuracy gains.
3. **Tiered Certification Rule:**
   - **Tier 2 (`24 cases`, `r=1`):** Fast screening only — disqualifies weak models in 3–10 minutes; never sufficient alone for production sign-off.
   - **Tier 3 (`108 cases`, `r>=2` for release):** Required for final transition certification (`completion >= 95%`, `Security = 100%`, bounded regressions, McNemar paired check, and human accountable sign-off).
4. **Apple M2 Air 8 GB Hardware Discipline:** Strictly serial execution (`--auto-swap`), keep `>= 15 GB` free SSD for swap headroom, and maintain a lean two-model local stack (`qwen2.5-coder:7b` + `qwen3.5-4b-mlx`).

---

## Historical Foundation Roadmap (`v0.2` · 24 November 2026 · SCRUM-14)

| Epic | Work items | Deliverable |
|---|---|---|
| SCRUM-15 | SCRUM-14, 21–23 | Governance, UX, schemas, repository and CI |
| SCRUM-16 | SCRUM-24–26 | Library, discovery, review |
| SCRUM-17 | SCRUM-27–29 | Research DNA, contribution flow, convergence |
| SCRUM-18 | SCRUM-30–31 | Architecture and differentiation |
| SCRUM-19 | SCRUM-32–34 | Experiments and academy |
| SCRUM-20 | SCRUM-35–36 | Quality and foundation acceptance |

## Delivery gates and dependencies
| Gate | Depends on | Exit evidence |
|---|---|---|
| G1 Foundation | SCRUM-14, 21 | Reviewed charter, agreed UX, privacy decision; explicit merge approval |
| G2 Data and preview | G1; SCRUM-22, 23 | Validated schemas, private preview, reproducible build and CI |
| G3 Seed journey | G2; SCRUM-24, 26, 27 | One verified paper through reviewed finding to interactive traceability; seed register status explicit |
| G4 Visual intelligence | G3; SCRUM-28, 29 | Contribution filters, overlap, contradictions, provenance and maturity visible |
| G5 Discovery | G2; SCRUM-25, 26 | Approved sources, deduplication, retry and review queue demonstrated |
| G6 Architecture and learning | G3–G4; SCRUM-30, 31, 34 | Versioned proposals, source-backed lessons and differentiation evidence |
| G7 Experiments | G2–G3; SCRUM-32, 33 | Authorised protocols and reproducible evidence; actual versus simulated clearly separated |
| G8 Foundation acceptance | G1–G7; SCRUM-35, 36 | Assurance results, unresolved risks, human acceptance or deferral |

G1 document/UX baseline does not close SCRUM-14: its schema acceptance criterion is fulfilled through SCRUM-22. Quality assurance applies throughout, not only G8. Discovery and review may run alongside visual development. Eight one-week iterations are an indicative planning horizon only, not a deadline for scientific acceptance. No sprint dates or estimates committed.

## Initial risks
- Scope expansion: prioritise one end-to-end research journey before scaling.
- Weak or contaminated evidence: review provenance, independence, limitations and counterexamples.
- API failures or cost: bounded runs, caching, rate limits and explicit spending approval.
- Misleading graphs: typed edges, review state and maturity; no consensus inferred from counts.
- Publication exposure: private preview, explicit approval and licensing checks.
- Governance conflict: formal PROGRESS-001 amendment required; core repository unchanged by this PR.
