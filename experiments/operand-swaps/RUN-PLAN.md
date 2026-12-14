# RP-016 · Eight-request Qwen run plan

**Completed 30 November 2026.** The Founder approved the eight-request executable plan (SHA-256 `ae68cb0f3ea813190e95bd698e640b3d851c530bc3a1d6805ef8f9028337bc1b`) and its one-run PROGRESS-001 exception. Both GGUF and MLX scored 4/4 exact answers and 2/2 consistent pairs. The signed readback and pause check passed. [Results and per-request timings](../../../uacee-core-rp016/output/evidence/rp016-preparation/RESULT.md)

**Initial planning check, 30 November 2026.** The request schedule and its byte-level inputs have been verified offline. Execution readiness is on hold. The Mac needs the pinned GGUF bundle restored and a CHRONOS path that can enforce exactly eight requests. The existing 60-request handoff rejected this plan in its read-only validator.

| Plan identity | Value |
| --- | --- |
| Reserved run ID | `e6d0bce2-b830-4ed1-82df-bf40e3c2a264` |
| SHA-256 of the exact research plan file | `1dfb427b38aad0f36027e07b09652d4ce332f58f72a2527349ff94913c740193` |
| Target | Apple M2, 8 GiB, macOS build 26B131 |
| Question | Do both Qwen 3.5 4B configurations return the same integer when these operands are swapped? |

The Founder Mac retains the machine-readable research plan and its host paths. [Prompts and expected answers](pairs.json) · [Reviewed scoring rules](REVIEW.md) · [On-Mac file verification](runtime-readback.json)

## Schedule

One pass in each backend, GGUF first. Each slot starts with the same single-turn template, with no conversation history. No warm-up completion or retry is budgeted.

| GGUF slot | MLX slot | Expression | Expected exact text |
| --- | --- | --- | --- |
| 1 | 5 | 17 + 26 | `43` |
| 2 | 6 | 26 * 17 | `442` |
| 3 | 7 | 26 + 17 | `43` |
| 4 | 8 | 17 * 26 | `442` |

The JSON stores the exact UTF-8 request text and SHA-256 for each slot. For each original orientation the builder matched all three recorded requests from the signed reference run on that backend. For each swap it changed only the operand order inside the original prompt. GGUF uses the HTTP request body and its untrimmed `content` field. MLX uses the SDK prompt and settings and its untrimmed `nonReasoningContent` field. A successful capture must record the terminal status and bind the raw evidence to its scheduled slot. The MLX request hash covers the SDK arguments.

## Initial readiness on this Mac

| Check | Offline result |
| --- | --- |
| Runtime and supporting files at the 41 recorded paths | 19 matched their expected hashes. This includes all 13 MLX model and engine files. |
| GGUF bundle | 21 paths under the former temporary staging directory were missing, including the model, projector, server, archive and libraries. The five installed LM Studio llama-server copies checked had different hashes from the pinned standalone build. |
| LM Studio CLI | The regular `lms` path had a different digest. A bundled copy in Bionic matched the required digest. The current driver derives LM Studio's preferences directory from the CLI path. Stage the verified bytes at a compatible location during remediation. |
| CHRONOS | The installed-project validator fixes the historical workload and a 60-request budget. It returned `LIVE_PLAN_INVALID` for this candidate before any model dispatch. The signed SCRUM-8 runner and deployment were left in place. |
| Inference | The read-only Mac idle check passed. No model request or grant was issued during preparation. |

**Actions identified in the initial check.** Restore and verify the GGUF bundle, resolve the CLI location, and bind this schedule to a reviewed runner that enforces eight slots and rejects a ninth, retry, or out-of-order submission. Check request receipts, terminal handling, stop-on-pressure, cleanup and pause using scripted responses first. Bind the runner, files, requests and scoring to the final execution digest presented to the Founder. The earlier one-run PROGRESS-001 grants were scoped to other runs.

From the research checkout, `python3 -B scripts/prepare_operand_swap_plan.py --check` rebuilds the exact schedule from the local signed reference and compares it with the saved bytes. `--audit-files` reports hashes and missing files at the recorded locations. Both commands operate offline.
