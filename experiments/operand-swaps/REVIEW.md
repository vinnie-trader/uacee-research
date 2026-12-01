# RP-016 operand-swap benchmark review

**Assurance and Codex both recommend PASS for offline use of the four prompts and their scorer.** Both reviewers closed the only finding after retesting revision `f39ad9b119a61c37c509c7364ef7f7e7846dd4f8` on 30 November 2026. Live Qwen results were pending at the time of that review. [Protocol](README.md) · [Prompts and expected answers](pairs.json)

| Reviewer | Initial review of `7d27cb097bd2` | Independent retest of `f39ad9b119a6` |
| --- | --- | --- |
| Assurance | Confirmed the two original prompts, answers 43 and 442, and all four oracle-review file hashes against the SCRUM-8 records. Reproduced the RP-016 passage receipt. Checked 225 constructed scoring combinations. Held use of the original CLI for captured evidence. | PASS. Duplicate case and reply fields, including equivalent escaped spellings, produced exit code 2 with no score. Missing, formatted and incorrect responses kept their expected counts. |
| Codex | Verified the swap transformation and reproduced the worked example. Showed that changing the order of two conflicting replies changed the reported number of correct answers. | PASS. Eight conflicting input variants produced exit code 2 and empty standard output. The revised scorer matched the original results for all 392 unambiguous synthetic comparisons. |

## Finding and resolution

On the original revision, a file could include two values for the same reply. With all other answers correct, giving `42` followed by `43` for the original addition prompt scored 4/4. Reversing those values scored 3/4. The revised CLI rejects repeated JSON fields throughout the response and plan files before scoring. The full offline suite passed all 16 tests, including seven dedicated to this pilot. [Scorer](../../scripts/score_operand_swaps.py) · [CLI regression tests](../../tests/test_operand_swaps.py)

The reviewed prompt file has SHA-256 `2106cbbe5ecdf3193c2b2f1e9ba8614c268e8a4a838eba47db9c6da849386a68`. The fix preserved these four prompts and the signed SCRUM-8 baseline.

## Scope of the pre-run decision

One future pass covers four prompts per Qwen setup, eight responses total. Those observations can describe correctness and consistency on the two arithmetic pairs. A claim about repeatability, the cause of a discrepancy or general backend superiority needs a different study. A future live plan must pin the rendered request bytes, identify the answer field used for each backend, and associate each raw response or missing slot with its run and request. Separate Founder approval is required for execution. Live inference remained paused. SCRUM-43 integrated acceptance remains open.

## Subsequent run and offline replay

On 30 November 2026 the Founder authorised one pass on the M2 Mac. Run `e6d0bce2-b830-4ed1-82df-bf40e3c2a264` returned four exact answers and two consistent operand-swap pairs on each backend, with eight requests and zero retries. On 1 December the offline replay reproduced both archived score objects using the pinned scorer. All eight distinct recorded request payloads matched their scheduled SHA-256 hashes. The archive records successful cleanup for each backend. Human review of the register entry remains pending. [Core run report and archive at the reviewed revision](https://github.com/vinnie-trader/uacee-core/blob/09551a7a8c68fdffda12085c1c8d9ded14c023b3/output/evidence/rp016-preparation/RESULT.md)
