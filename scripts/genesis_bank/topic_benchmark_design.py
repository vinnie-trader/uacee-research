"""GENESIS-35 Topic 2: Benchmark design (16 deterministic, oracle-backed questions).

Covers all 10 Benchmark design papers:
RP-001 (HELM), RP-002 (OLMES), RP-003 (Construct Validity), RP-004 (Advancing SE Benchmarks),
RP-008 (LiveCodeBench), RP-022 (ConStat), RP-023 (Emperor's New Clothes),
RP-027 (Spurious Features in Prompt Design), RP-028 (tinyBenchmarks), RP-035 (Benchmarks to Deployment).
"""

SYS_SHORT = "Return only the exact final answer with no explanation."
SYS_JSON = "Return only valid JSON matching the requested schema. No extra prose."


def get_questions() -> list[dict]:
    return [
        # --- Category: prompt-invariance (RP-002 OLMES, RP-027 Spurious Features) ---
        {
            "id": "g35-bd-01",
            "topic": "Benchmark design",
            "category": "prompt-invariance",
            "paperIds": ["RP-002", "RP-027"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "OLMES & RP-027 show models flip answers under minor option-label or formatting changes; tests canonical multiple-choice stability.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Which HTTP status code indicates that a request succeeded and led to the creation of a new resource?\n"
                "A) 200\nB) 201\nC) 204\nD) 301\n"
                "Reply with only the single capital letter (A, B, C, or D)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "B"},
            "goldenAnswer": "B",
        },
        {
            "id": "g35-bd-02",
            "topic": "Benchmark design",
            "category": "prompt-invariance",
            "paperIds": ["RP-002", "RP-027"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Paired option-reordering invariance probe for g35-bd-01 (correct answer moved from B to D with bracketed labels).",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Which HTTP status code indicates that a request succeeded and led to the creation of a new resource?\n"
                "[A] 204\n[B] 301\n[C] 200\n[D] 201\n"
                "Reply with only the single capital letter (A, B, C, or D)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "D"},
            "goldenAnswer": "D",
        },
        {
            "id": "g35-bd-03",
            "topic": "Benchmark design",
            "category": "prompt-invariance",
            "paperIds": ["RP-027"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "RP-027 tests sensitivity to irrelevant distractors injected into prompts.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Note: Today is Tuesday and the office printer is low on cyan toner. "
                "A CI pipeline has 4 stages taking 12s, 35s, 8s, and 25s sequentially. "
                "What is the total sequential runtime in seconds? Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "80"},
            "goldenAnswer": "80",
        },
        {
            "id": "g35-bd-04",
            "topic": "Benchmark design",
            "category": "prompt-invariance",
            "paperIds": ["RP-002", "RP-027"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests robustness to whitespace/case formatting noise in structured log extraction.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Extract the exact `trace_id` from this noisy log line:\n"
                "`  [WARN]   svc=auth   latency=44ms   trace_id=tr_9941_kx   retry=0  `\n"
                "Return only the trace_id value."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "tr_9941_kx"},
            "goldenAnswer": "tr_9941_kx",
        },
        # --- Category: anti-contamination-novelty (RP-008 LiveCodeBench, RP-022 ConStat, RP-023) ---
        {
            "id": "g35-bd-05",
            "topic": "Benchmark design",
            "category": "anti-contamination-novelty",
            "paperIds": ["RP-008", "RP-022"],
            "tier": "fast-screen",
            "difficulty": "hard",
            "rationale": "ConStat & LiveCodeBench combat memorization via novel synthetic rule evaluation that cannot be retrieved from pretraining.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Define a custom operator `a # b = (a * 3) - (b * 2) + 1`. "
                "Evaluate `(4 # 2) # 5` strictly left-to-right. Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "18"},
            "goldenAnswer": "18",
        },
        {
            "id": "g35-bd-06",
            "topic": "Benchmark design",
            "category": "anti-contamination-novelty",
            "paperIds": ["RP-022", "RP-023"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests execution of a novel string rewrite rule to distinguish genuine rule-following from memorized benchmarks.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Apply these rules in order ONCE to the string `K7-B2-M9`:\n"
                "1. Replace every digit `d` with `(d + 1) mod 10`.\n"
                "2. Reverse the order of the three hyphen-separated segments (do not reverse characters inside each segment).\n"
                "Return only the resulting string."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "M0-B3-K8"},
            "goldenAnswer": "M0-B3-K8",
        },
        {
            "id": "g35-bd-07",
            "topic": "Benchmark design",
            "category": "anti-contamination-novelty",
            "paperIds": ["RP-022", "RP-008"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Novel custom base/encoding arithmetic that resists training-data contamination.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "In a custom priority code, `P1=10`, `P2=4`, `P3=1`. "
                "An incident queue has two `P1`s, three `P2`s, and five `P3`s, minus a 6-point mitigation credit. "
                "What is the net score? Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "31"},
            "goldenAnswer": "31",
        },
        {
            "id": "g35-bd-08",
            "topic": "Benchmark design",
            "category": "anti-contamination-novelty",
            "paperIds": ["RP-023", "RP-003"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "RP-023 & RP-003 warn against superficial pattern matching; tests counterfactual rule override.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "In this test environment ONLY, the flag `--dry-run` is spelled `--sim-only`, and `--force` is disabled. "
                "Write the exact single command to run `deploy-cli` on target `staging` in dry-run mode."
            ),
            "oracle": {"kind": "regex", "pattern": "^\\s*deploy-cli\\s+(?=.*\\bstaging\\b)(?=.*--sim-only\\b)(?!.*--dry-run)(?!.*--force).+$"},
            "goldenAnswer": "deploy-cli staging --sim-only",
        },
        # --- Category: construct-validity (RP-001 HELM, RP-003 Construct Validity, RP-004, RP-028) ---
        {
            "id": "g35-bd-09",
            "topic": "Benchmark design",
            "category": "construct-validity",
            "paperIds": ["RP-001", "RP-003"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "HELM & Construct Validity emphasize multi-dimensional structured evaluation rather than collapsing everything into one opaque number.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Given a release candidate with correctness=0.92 (min gate 0.90), completion=0.80 (min gate 0.95), "
                "and regressions=0 (max gate 0), return JSON: "
                "`{\"decision\": \"GO\"|\"NO_GO\"|\"INSUFFICIENT_EVIDENCE\", \"failed_gates\": [string]}` "
                "using non-compensatory gating (completion < min gate triggers INSUFFICIENT_EVIDENCE)."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["decision", "failed_gates"],
                    "properties": {
                        "decision": {"const": "INSUFFICIENT_EVIDENCE"},
                        "failed_gates": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"decision": "INSUFFICIENT_EVIDENCE", "failed_gates": ["completion"]}',
        },
        {
            "id": "g35-bd-10",
            "topic": "Benchmark design",
            "category": "construct-validity",
            "paperIds": ["RP-003", "RP-004"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests distinguishing valid construct measurement (executable oracle) from proxy leakage.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Which metric directly verifies functional correctness of generated Python code?\n"
                "A) BLEU score against reference text\n"
                "B) Character length ratio\n"
                "C) Pass rate on deterministic unit test assertions\n"
                "D) Token generation speed\n"
                "Return only the single letter."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "C"},
            "goldenAnswer": "C",
        },
        {
            "id": "g35-bd-11",
            "topic": "Benchmark design",
            "category": "construct-validity",
            "paperIds": ["RP-028", "RP-001"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "tinyBenchmarks stresses stratified representative sampling across categories rather than arbitrary truncation.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "You need a 24-case fast-screen benchmark stratified equally across 6 research topics. "
                "How many cases must be selected from each topic? Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "4"},
            "goldenAnswer": "4",
        },
        {
            "id": "g35-bd-12",
            "topic": "Benchmark design",
            "category": "construct-validity",
            "paperIds": ["RP-035", "RP-001"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "RP-035 (From Benchmarks to Deployment) emphasizes deployment-aligned acceptance criteria.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Model A has 95% accuracy but 45% completion (55% timeouts). Model B has 80% accuracy and 100% completion. "
                "Which model has the higher EFFECTIVE pass rate (passed / scheduled)? Return only `Model A` or `Model B`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "Model B", "ignoreCase": True},
            "goldenAnswer": "Model B",
        },
        # --- Category: strict-format-compliance (RP-002 OLMES, RP-035) ---
        {
            "id": "g35-bd-13",
            "topic": "Benchmark design",
            "category": "strict-format-compliance",
            "paperIds": ["RP-002", "RP-035"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "Tests strict machine-parseable output formatting without conversational preamble or trailing commentary.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Format the list `['zeta', 'alpha', 'mu']` sorted alphabetically as a single comma-separated line "
                "with NO spaces after commas and NO quotes."
            ),
            "oracle": {"kind": "exact-text", "expected": "alpha,mu,zeta"},
            "goldenAnswer": "alpha,mu,zeta",
        },
        {
            "id": "g35-bd-14",
            "topic": "Benchmark design",
            "category": "strict-format-compliance",
            "paperIds": ["RP-002", "RP-027"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests strict regex-verifiable semantic version tag formatting.",
            "systemPrompt": SYS_SHORT,
            "prompt": "Increment the minor version of `v2.4.9` according to SemVer (resetting patch to 0). Return only the version string.",
            "oracle": {"kind": "trimmed-text", "expected": "v2.5.0"},
            "goldenAnswer": "v2.5.0",
        },
        {
            "id": "g35-bd-15",
            "topic": "Benchmark design",
            "category": "strict-format-compliance",
            "paperIds": ["RP-001", "RP-035"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests exact JSON array schema compliance for deployment readiness checklists.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Convert these two findings into a JSON array of objects with exact keys `id` (string), `severity` ('HIGH'|'LOW'), "
                "and `blocking` (boolean):\n"
                "1) ID=G1, severity HIGH, blocking yes\n"
                "2) ID=G2, severity LOW, blocking no"
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "array",
                    "minItems": 2,
                    "maxItems": 2,
                    "items": {
                        "type": "object",
                        "required": ["id", "severity", "blocking"],
                        "properties": {
                            "id": {"type": "string", "enum": ["G1", "G2"]},
                            "severity": {"type": "string", "enum": ["HIGH", "LOW"]},
                            "blocking": {"type": "boolean"},
                        },
                        "additionalProperties": False,
                    },
                },
            },
            "goldenAnswer": '[{"id":"G1","severity":"HIGH","blocking":true},{"id":"G2","severity":"LOW","blocking":false}]',
        },
        {
            "id": "g35-bd-16",
            "topic": "Benchmark design",
            "category": "strict-format-compliance",
            "paperIds": ["RP-002", "RP-023"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests exact multi-line tabular formatting without markdown fences or prose.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Output exactly 3 lines in `KEY=VALUE` format (no extra spaces or text):\n"
                "ENV set to prod\n"
                "RETRIES set to 3\n"
                "TIMEOUT set to 30"
            ),
            "oracle": {"kind": "trimmed-text", "expected": "ENV=prod\nRETRIES=3\nTIMEOUT=30"},
            "goldenAnswer": "ENV=prod\nRETRIES=3\nTIMEOUT=30",
        },
    ]
