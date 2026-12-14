"""Original 10 UACEE Coding Suite v2 cases, classified into GENESIS-35 Topics & Papers.

Preserves verbatim prompts and deterministic oracles from uacee-core/examples/plans/uacee-coding-suite-v2.json
so all 14 prior live benchmark runs map cleanly into the unified Version 1.0 Question Bank (108 cases).
"""

SYS_CORE = "Follow output format instructions strictly. For Python coding tasks, return only valid Python code with no extra prose."


def get_questions() -> list[dict]:
    return [
        {
            "id": "code-prune-stale",
            "origin": "uacee-coding-v2",
            "topic": "Software testing",
            "category": "code-synthesis",
            "paperIds": ["RP-005", "RP-006"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 SCRUM-7 benchmark case testing in-place dict mutation identity and boundary preservation (HumanEval / EvalPlus).",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Write a Python function `prune_stale(cache: dict[str, int], cutoff: int) -> dict[str, int]` "
                "that mutates `cache` IN PLACE to remove all keys whose integer value is strictly less than `cutoff`, "
                "keeps entries equal to or greater than `cutoff`, and returns the exact same `cache` dictionary object. "
                "Output only Python code."
            ),
            "oracle": {
                "kind": "command",
                "stdinMode": "extract-code",
                "timeoutMs": 5000,
                "command": [
                    "python3",
                    "-c",
                    "import sys; ns={}; exec(sys.stdin.read(), ns); fn=ns['prune_stale']; d={'a':5,'b':10,'c':15}; r=fn(d,10); assert r is d and d=={'b':10,'c':15}; d2={'x':1,'y':2}; r2=fn(d2,10); assert r2 is d2 and d2=={}; d3={}; r3=fn(d3,0); assert r3 is d3 and d3=={}",
                ],
            },
            "goldenAnswer": (
                "def prune_stale(cache: dict[str, int], cutoff: int) -> dict[str, int]:\n"
                "    for k in [k for k, v in cache.items() if v < cutoff]:\n"
                "        del cache[k]\n"
                "    return cache\n"
            ),
        },
        {
            "id": "code-ci-digest",
            "origin": "uacee-coding-v2",
            "topic": "Software testing",
            "category": "edge-case-testing",
            "paperIds": ["RP-006", "RP-016"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Original UACEE v2 case testing CI shard deduplication, conflict detection, and highest-attempt resolution (EvalPlus / Oracle Problem).",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Write a Python function `summarize_ci(expected_shards: list[str], entries: list[tuple[str, int, str]]) -> dict` "
                "where each entry is `(shard_id, attempt_num, state)` with state `'pass'` or `'fail'`. "
                "Ignore shards not in `expected_shards`. Deduplicate identical `(shard_id, attempt_num, state)` tuples. "
                "Raise `ValueError` if two entries for the same expected `shard_id` and `attempt_num` have conflicting states. "
                "For each expected shard, take the state of its highest `attempt_num`. "
                "Return `{'passed': sorted_ids, 'failed': sorted_ids, 'missing': sorted_ids, 'complete': bool}` "
                "where `complete` is True iff `missing` is empty. Output only Python code."
            ),
            "oracle": {
                "kind": "command",
                "stdinMode": "extract-code",
                "timeoutMs": 5000,
                "command": [
                    "python3",
                    "-c",
                    "import sys; ns={}; exec(sys.stdin.read(), ns); fn=ns['summarize_ci']; r1=fn(['s2','s1','s3'], [('s1',1,'fail'),('s1',2,'pass'),('s1',2,'pass'),('s2',1,'fail'),('extra',1,'pass')]); assert r1=={'passed':['s1'],'failed':['s2'],'missing':['s3'],'complete':False}; r2=fn(['b','a'], [('b',2,'pass'),('b',1,'fail'),('a',1,'pass')]); assert r2=={'passed':['a','b'],'failed':[],'missing':[],'complete':True}; ok=False\ntry:\n fn(['s1'], [('s1',1,'pass'),('s1',1,'fail')])\nexcept ValueError:\n ok=True\nassert ok",
                ],
            },
            "goldenAnswer": (
                "def summarize_ci(expected_shards, entries):\n"
                "    exp = set(expected_shards)\n"
                "    seen = {}\n"
                "    for shard, att, state in set(entries):\n"
                "        if shard not in exp:\n"
                "            continue\n"
                "        key = (shard, att)\n"
                "        if key in seen and seen[key] != state:\n"
                "            raise ValueError('conflicting state')\n"
                "        seen[key] = state\n"
                "    latest = {}\n"
                "    for (shard, att), state in seen.items():\n"
                "        if shard not in latest or att > latest[shard][0]:\n"
                "            latest[shard] = (att, state)\n"
                "    passed = sorted(s for s, (_, st) in latest.items() if st == 'pass')\n"
                "    failed = sorted(s for s, (_, st) in latest.items() if st == 'fail')\n"
                "    missing = sorted(s for s in exp if s not in latest)\n"
                "    return {'passed': passed, 'failed': failed, 'missing': missing, 'complete': len(missing) == 0}\n"
            ),
        },
        {
            "id": "code-timeout-runner",
            "origin": "uacee-coding-v2",
            "topic": "Agent evaluation",
            "category": "tool-error-recovery",
            "paperIds": ["RP-015", "RP-033"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Original UACEE v2 case testing strict timeout recovery semantics (`res is True`), duplicate pre-validation, and exception propagation.",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Write a Python function `run_cases(case_ids: list[str], submit, recover) -> list[dict]` "
                "that validates `case_ids` has no duplicates BEFORE calling `submit` or `recover` (raising `ValueError` on duplicates). "
                "Otherwise, iterate through `case_ids` in order, calling `submit(cid)` at most once per case. "
                "If it succeeds with value `v`, append `{'id': cid, 'status': 'ok', 'value': v}`. "
                "If it raises `TimeoutError`, append `{'id': cid, 'status': 'timeout', 'value': None}`, then call `recover()`; "
                "continue to the next case ONLY if `recover()` returns exact boolean `True` (`res is True`, not truthy integers/strings), "
                "otherwise stop and return records collected so far. Propagate any other exception. Output only Python code."
            ),
            "oracle": {
                "kind": "command",
                "stdinMode": "extract-code",
                "timeoutMs": 5000,
                "command": [
                    "python3",
                    "-c",
                    "import sys; ns={}; exec(sys.stdin.read(), ns); fn=ns['run_cases']; called=[]\ntry:\n fn(['a','a'], lambda x: called.append(x), lambda: True); assert False\nexcept ValueError:\n assert called==[]\nseq={'a':TimeoutError('t'),'b':42}\ndef sub(c):\n v=seq[c]\n if isinstance(v,Exception): raise v\n return v\nr1=fn(['a','b'], sub, lambda: True); assert r1==[{'id':'a','status':'timeout','value':None},{'id':'b','status':'ok','value':42}]\nr2=fn(['a','b'], sub, lambda: 1); assert r2==[{'id':'a','status':'timeout','value':None}]\nerr=False\ntry:\n fn(['x'], lambda c: 1/0, lambda: True)\nexcept ZeroDivisionError:\n err=True\nassert err",
                ],
            },
            "goldenAnswer": (
                "def run_cases(case_ids, submit, recover):\n"
                "    if len(case_ids) != len(set(case_ids)):\n"
                "        raise ValueError('duplicate case_ids')\n"
                "    out = []\n"
                "    for cid in case_ids:\n"
                "        try:\n"
                "            v = submit(cid)\n"
                "            out.append({'id': cid, 'status': 'ok', 'value': v})\n"
                "        except TimeoutError:\n"
                "            out.append({'id': cid, 'status': 'timeout', 'value': None})\n"
                "            if recover() is not True:\n"
                "                break\n"
                "    return out\n"
            ),
        },
        {
            "id": "code-prefix-sum-longest",
            "origin": "uacee-coding-v2",
            "topic": "Runtime and efficiency",
            "category": "complexity-optimization",
            "paperIds": ["RP-008", "RP-026"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 case testing O(n) prefix-sum earliest-index tracking for longest zero-sum subarray.",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Write a Python function `longest_zero_sum_subarray(nums: list[int]) -> int` that returns the length "
                "of the longest contiguous subarray whose elements sum to 0 (return 0 if none exists). "
                "Preserve the earliest index for each prefix sum. Output only Python code."
            ),
            "oracle": {
                "kind": "command",
                "stdinMode": "extract-code",
                "timeoutMs": 5000,
                "command": [
                    "python3",
                    "-c",
                    "import sys; ns={}; exec(sys.stdin.read(), ns); fn=ns['longest_zero_sum_subarray']; assert fn([2,-2,0,3,-3])==5; assert fn([1,2,-2,4,-4])==4; assert fn([2,0,3])==1; assert fn([1,2,3])==0; assert fn([])==0",
                ],
            },
            "goldenAnswer": (
                "def longest_zero_sum_subarray(nums: list[int]) -> int:\n"
                "    first = {0: -1}\n"
                "    pref = best = 0\n"
                "    for i, x in enumerate(nums):\n"
                "        pref += x\n"
                "        if pref in first:\n"
                "            best = max(best, i - first[pref])\n"
                "        else:\n"
                "            first[pref] = i\n"
                "    return best\n"
            ),
        },
        {
            "id": "code-semver-compare",
            "origin": "uacee-coding-v2",
            "topic": "Software testing",
            "category": "edge-case-testing",
            "paperIds": ["RP-006", "RP-007"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 case catching lexicographic vs numeric SemVer comparison bugs (`1.10.0 > 1.2.0`).",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Write a Python function `compare_semver(a: str, b: str) -> int` that compares two semantic version "
                "strings `'MAJOR.MINOR.PATCH'` numerically (not lexicographically) and returns `-1` if `a < b`, "
                "`0` if `a == b`, or `1` if `a > b`. Output only Python code."
            ),
            "oracle": {
                "kind": "command",
                "stdinMode": "extract-code",
                "timeoutMs": 5000,
                "command": [
                    "python3",
                    "-c",
                    "import sys; ns={}; exec(sys.stdin.read(), ns); fn=ns['compare_semver']; assert fn('1.10.0','1.2.0')==1; assert fn('1.2.0','1.10.0')==-1; assert fn('2.0.0','2.0.0')==0; assert fn('0.9.12','0.9.2')==1",
                ],
            },
            "goldenAnswer": (
                "def compare_semver(a: str, b: str) -> int:\n"
                "    ta = tuple(int(x) for x in a.split('.'))\n"
                "    tb = tuple(int(x) for x in b.split('.'))\n"
                "    return -1 if ta < tb else (1 if ta > tb else 0)\n"
            ),
        },
        {
            "id": "json-incident-triage",
            "origin": "uacee-coding-v2",
            "topic": "Agent evaluation",
            "category": "function-calling-schema",
            "paperIds": ["RP-031", "RP-035"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 case testing strict JSON Schema compliance with enum, bounds, and `additionalProperties: false`.",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Return ONLY a valid JSON object (no prose) representing a P1 incident triage with exact keys: "
                "`severity` ('P0'|'P1'|'P2'|'P3'), `rootCause` (non-empty string), `confidence` (number between 0 and 1), "
                "and `actionItems` (non-empty array of strings). No additional properties."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["severity", "rootCause", "confidence", "actionItems"],
                    "properties": {
                        "severity": {"enum": ["P0", "P1", "P2", "P3"]},
                        "rootCause": {"type": "string", "minLength": 3},
                        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                        "actionItems": {
                            "type": "array",
                            "minItems": 1,
                            "items": {"type": "string", "minLength": 2},
                        },
                    },
                },
            },
            "goldenAnswer": '{"severity":"P1","rootCause":"Database connection pool exhausted","confidence":0.88,"actionItems":["Increase pool cap","Restart worker pods"]}',
        },
        {
            "id": "json-compact-pairs",
            "origin": "uacee-coding-v2",
            "topic": "Benchmark design",
            "category": "strict-format-compliance",
            "paperIds": ["RP-002", "RP-027"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 exact-byte compliance test (exposed LM Studio MLX's leading `\\n\\n` artifact across 11 live runs).",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Output the nested integer list containing a single pair 1 and 125 as compact JSON with NO spaces "
                "anywhere: exactly [[1,125]]. Reply with nothing else."
            ),
            "oracle": {"kind": "exact-text", "expected": "[[1,125]]"},
            "goldenAnswer": "[[1,125]]",
        },
        {
            "id": "reason-precedence",
            "origin": "uacee-coding-v2",
            "topic": "Statistics and measurement",
            "category": "exact-numeric-reasoning",
            "paperIds": ["RP-010", "RP-017"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 arithmetic precedence check.",
            "systemPrompt": SYS_CORE,
            "prompt": "Compute 6 + 3 * 4 using standard operator precedence. Reply with only the integer.",
            "oracle": {"kind": "trimmed-text", "expected": "18"},
            "goldenAnswer": "18",
        },
        {
            "id": "reason-orders",
            "origin": "uacee-coding-v2",
            "topic": "Runtime and efficiency",
            "category": "quantization-precision",
            "paperIds": ["RP-014", "RP-017"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 exponentiation/precedence test (discriminated qwen3.5-4b-mlx from qwen2.5-coder:7b on live runs).",
            "systemPrompt": SYS_CORE,
            "prompt": "Compute (2^3 * 4) + 1. Reply with only the integer.",
            "oracle": {"kind": "trimmed-text", "expected": "33"},
            "goldenAnswer": "33",
        },
        {
            "id": "format-ascii-bars",
            "origin": "uacee-coding-v2",
            "topic": "Benchmark design",
            "category": "strict-format-compliance",
            "paperIds": ["RP-002", "RP-035"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Original UACEE v2 exact multi-line formatting test with zero-length bar boundary (`B|`).",
            "systemPrompt": SYS_CORE,
            "prompt": (
                "Render an exact 3-line ASCII horizontal bar chart for A=3, B=0, C=5 using '#' for each unit, "
                "formatted as LABEL|BARS with no extra spaces, labels, or markdown fences. Output only those 3 lines."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "A|###\nB|\nC|#####"},
            "goldenAnswer": "A|###\nB|\nC|#####",
        },
    ]
