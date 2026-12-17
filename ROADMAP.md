# UACEE — Strategic Roadmap (`v3.1+` · AI Model Change-Control & Release-Gating)

**Updated:** 17 December 2026  
**Positioning:** *Release-Gating & Signed Change-Control for Production AI Models* (NOT a public LLM benchmark leaderboard).  
**Baseline Locked:** `uacee-core` `main @ 9b086d2` · tag **`v3.0.0`** (`217/217` tests green on macOS `sandbox-exec` + Linux `bwrap`) · `uacee-research` `v2.5.1` (`108/108` golden PASS / bogus FAIL).

---

## 1. Strategic Pivot & Roadmap Alignment Audit (17 Dec 2026)

| Prior Item | Previous Direction | Alignment with CRITIC Strategy | Disposition |
| :--- | :--- | :--- | :--- |
| `uacee-core v3.0.0` (`SCRUM-57`–`60`) | OS sandbox, clustered `r>1` stats, `INCONCLUSIVE` gates, Ed25519 signing, verified dashboard, live 108-case routed proof | **100% Foundation** — provides the exact hardened governance core enterprises need | **DONE & LOCKED (`v3.0.0`)** |
| `GENESIS-35` (108-case suite) | Expanding general benchmark suites | **Keep frozen as built-in demo / calibration pack** — do *not* drift into a public benchmark repo | **FROZEN (Demo / Calibration)** |
| `SCRUM-51` (RapidMLX comparison) | Local runtime shootout | **Misaligned (benchmarking drift)** | **PARKED (Backlog)** |
| `SCRUM-54` (Model-native prompt formats) | Benchmark tuning | **Misaligned (benchmarking drift)** | **PARKED (Backlog)** |
| `SCRUM-56` (Research README) | Public credibility & walkthrough | **Partially aligned** — supports Move 2 teardowns | **DEFERRED TO MOVE 2** |

---

## 2. Active Three-Pointer Execution Roadmap (90-Day Plan)

### Move 1 — `v3.1`: 5-Minute "Bring Your Own Workload" & CI Gate *(Days 1–14 · ACTIVE)*
**Goal:** Eliminate onboarding friction so any developer or CTO can point UACEE at *their own* 20–50 production tasks and get a signed `FROM → TO` `GO / NO_GO / INCONCLUSIVE` Audit PDF in under 5 minutes.

- **Goal 1.1 — `uacee import` CLI (`CSV` / `JSONL` / OpenAI-style logs $\rightarrow$ `RunPlan`):**
  - Convert real prompt/expected/test logs into a validated `schemaVersion: "2.0"` `RunPlan` in 1 command.
  - Built-in PII / secret redaction pre-check (`--redact-secrets`) so sensitive production logs never leak into plans or cloud calls.
  - Support smart defaults (`trimmed-text`, `json-schema`, `regex`, `command`, `git-patch`) plus a clean interactive or flag-driven `uacee init` wizard.
- **Goal 1.2 — Drop-In GitHub Actions PR Gate (`.github/workflows` / `uacee-gate`):**
  - Reusable GitHub Action that runs `FROM → TO` on pull requests modifying model IDs, prompts, or routing configs.
  - Posts a concise PR comment with `GO / CONDITIONAL_GO / NO_GO / INCONCLUSIVE`, McNemar p-value, Security regression status, and Coverage Ledger; exits non-zero on `NO_GO` or mandatory `INCONCLUSIVE`.
- **Goal 1.3 — 5-Minute Quickstart & "Bring Your Own Repo" Proof:**
  - End-to-end tested quickstart (`README.md` + `examples/byow/`) proving a new user can go from raw `tasks.jsonl` to signed Audit PDF in `< 5` minutes.

---

### Move 2 — `v3.2`: Design Partners & Industry Credibility *(Days 15–45)*
**Goal:** Move from `0` external users to **3 real engineering teams** running UACEE on *their own* model-swap decisions, and establish UACEE's name in the industry through reproducible evidence.

- **Goal 2.1 — 3 Free "Model Cost-Cut & Safety Audits" (Design Partners):**
  - Partner with 3 real teams/founders evaluating a real model migration (e.g., Frontier Cloud $\rightarrow$ Flash/Mini/Local) in exchange for candid product feedback and permissioned anonymized case studies.
- **Goal 2.2 — 2–3 Reproducible "Production Migration Teardowns":**
  - Publish high-signal, receipt-backed teardowns (GitHub / HN / LinkedIn) — e.g., *"Migrating a Coding Agent from Frontier to Fast/Local Without Breaking Security"*, *"Catching Eval Cheats (`os._exit(0)`) with OS-Kernel Sandboxing"*, and *"Why Our Own Gate Refused to Stamp `GO` on an 82.4% Local Router"*.
- **Goal 2.3 — Weekly Model Drift Watchdog (CLI/Cron):**
  - Re-run a team's signed golden suite on a schedule and alert on `system_fingerprint` or pass-rate drift.

---

### Move 3 — `v3.3 / v4.0`: First Paid Enterprise Governance Pilot *(Days 46–90)*
**Goal:** Convert the #1 compliance/governance ask from Design Partners into UACEE's first paid enterprise pilot (\$25k–\$150k/yr tier).

- **Goal 3.1 — Enterprise Trust Anchors:** KMS / HSM / Sigstore keyless signing for `run-report.sig.json`.
- **Goal 3.2 — Multi-Party Human Sign-Off Workflow:** Cryptographic co-sign ledger (e.g., AI Lead + Security Lead approving `CONDITIONAL_GO` before prod deploy).
- **Goal 3.3 — Compliance Audit Pack:** Ready-to-file Audit PDF mapped to **EU AI Act**, **ISO 42001**, **SOC2**, and **Fed SR 11-7** model risk management, deployable 100% air-gapped inside customer VPCs.

---

## 3. Completed History (Archived Reference)

| Milestone | Scope | Status |
| :--- | :--- | :--- |
| **M1–M6 (`v2.0.0` → `v2.5.3`)** | Paired runner, auto-swap, 2048 Goldilocks, `--reuse-from`, TOST + RP-024, 6/6 adversarial audit closure | **DONE** |
| **`v3.0-A` (`SCRUM-57`)** | macOS Seatbelt (`sandbox-exec`) + Linux Bubblewrap (`bwrap`) OS sandbox & out-of-tree immutable grader | **DONE** |
| **`v3.0-B` (`SCRUM-58`)** | Clustered `r > 1` inference (Rao–Scott, Obuchowski/Newcombe, Durkalski–Obuchowski), `INCONCLUSIVE` gates & Coverage Ledger | **DONE** |
| **`v3.0-C` (`SCRUM-59`)** | Operator remote policy, detached Ed25519 attestation & verified dashboard import | **DONE** |
| **`v3.0-D` (`SCRUM-60`)** | Serial `N`-model router, live 108-case M2 Air validation (`89/108`, `0` Security reg), `v3.0.0` sign-off | **DONE (`v3.0.0`)** |
