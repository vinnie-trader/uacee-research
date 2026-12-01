# RP-016 arithmetic operand-swap pilot

**Live pilot completed on 30 November 2026.** GGUF and MLX each scored 4/4 exact answers and 2/2 consistent operand-swap pairs. [Standalone run report (PDF)](../../../uacee-core-rp016/output/pdf/RP-016-Qwen-Operand-Swap-Run.pdf) · [Signed run results](../../../uacee-core-rp016/output/evidence/rp016-preparation/RESULT.md)

Does swapping the operands change Qwen’s answer to the same addition or multiplication? These are the two commutative binary arithmetic fixtures from the signed ten-case SCRUM-8 workload. Their original prompts and exact expected answers are preserved here. Only the second prompt in each pair is new. This small pilot describes behaviour on these two operations and operands.

| Case | Original expression | Swapped expression | Expected reply to each |
| --- | --- | --- | --- |
| Addition | 17 + 26 | 26 + 17 | 43 |
| Multiplication | 17 * 26 | 26 * 17 | 442 |

[Exact prompt text and baseline digest](pairs.json) · [Eight-request run plan and readiness](RUN-PLAN.md) · [Related paper finding](../../library/findings/RF-016-001.html)

## Comparison protocol

Use the same four prompts and order for GGUF and MLX. For each setup send addition original, multiplication swapped, addition swapped, multiplication original. Use a fresh chat for each request on the same Mac with each backend’s pinned settings. Supply only the prompt text. Preserve the raw response or missing-response status, model/runtime and generation settings alongside each backend’s response file. One pass requires four requests per backend, eight total. Both sides would need fresh responses in that pass. The old SCRUM-8 measurements remain historical reference.

For a future run plan, pin the bytes sent to each backend’s raw-completion interface, including the prompt template. Record the response field used for scoring and preserve its text before trimming. Tie every response or missing slot to its run, backend, pair, orientation and request digest. With one observation per prompt, a difference describes that pass. Estimating repeatability or isolating the effect of operand order would require additional controls and repeats.

## How to read the score

| Measure | Counting rule |
| --- | --- |
| Correct answers / 4 scheduled | A reply matches the expected string exactly. Report missing replies separately. |
| Consistent pairs / comparable pairs | Both replies contain a single signed or unsigned ASCII integer and have equal numerical value. Surrounding whitespace, leading zeroes, and an optional sign are accepted for this comparison. Report coverage out of two scheduled pairs. |
| Consistent but numerically wrong pairs | Both parsed integers agree and differ from the independent arithmetic answer. A formatting-only exact-match failure does not count here. |

Missing or noninteger replies make the relationship unassessable. Each backend gets its own counts and per-case results. This descriptive pilot has no release threshold.

## Worked scorer check

The following responses are invented and can be used to exercise the offline scorer.

```json
{
  "addition": {"original": "42", "swapped": "42"},
  "multiplication": {"original": "442", "swapped": "441"}
}
```

This produces **1/4 exact answers, 1/2 consistent pairs and 1 consistently wrong pair**. The addition answers agree on the wrong value. The multiplication pair exposes a change when the operands are swapped.

From the research checkout run `python3 -B scripts/score_operand_swaps.py responses.json` on a saved response file. An explicit JSON `null` records a missing response. Duplicate case names or reply fields cause the CLI to stop without producing a score. The seven offline tests also cover fully correct answers, formatting, incomparable responses and incomplete input. Run `python3 -B -m unittest discover -s tests -p 'test_operand_swaps.py'`.
