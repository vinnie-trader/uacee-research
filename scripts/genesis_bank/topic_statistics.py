"""GENESIS-35 Topic 3: Statistics and measurement (16 deterministic, oracle-backed questions).

Covers all 7 Statistics and measurement papers:
RP-003 (Construct Validity), RP-010 (Statistical Approach to Model Evals),
RP-011 (Expanding Eval Toolbox with Statistical Models), RP-012 (Judging LLM-as-a-Judge),
RP-018 (Equivalence Tests / TOST), RP-024 (Repeatability and Reproducibility), RP-028 (tinyBenchmarks).
"""

SYS_SHORT = "Return only the exact final answer with no explanation."
SYS_JSON = "Return only valid JSON matching the requested schema. No extra prose."


def get_questions() -> list[dict]:
    return [
        # --- Category: exact-numeric-reasoning (RP-010, RP-011, RP-028) ---
        {
            "id": "g35-sm-01",
            "topic": "Statistics and measurement",
            "category": "exact-numeric-reasoning",
            "paperIds": ["RP-010", "RP-011"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "RP-010 emphasizes exact paired contingency accounting (improvements vs regressions) before applying McNemar's test.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "In a paired evaluation of 50 cases: both models passed 34, both failed 6, "
                "FROM passed while TO failed on 3, and FROM failed while TO passed on 7. "
                "What is TO's overall pass rate as a percentage (integer, e.g. 82%)?"
            ),
            "oracle": {"kind": "trimmed-text", "expected": "82%"},
            "goldenAnswer": "82%",
        },
        {
            "id": "g35-sm-02",
            "topic": "Statistics and measurement",
            "category": "exact-numeric-reasoning",
            "paperIds": ["RP-010", "RP-011"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests computing exact p50 (median) on an even-sized latency sample.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Given 6 latency measurements in ms: `[120, 480, 200, 150, 900, 260]`. "
                "What is the exact median (average of the two middle sorted values) in ms? Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "230"},
            "goldenAnswer": "230",
        },
        {
            "id": "g35-sm-03",
            "topic": "Statistics and measurement",
            "category": "exact-numeric-reasoning",
            "paperIds": ["RP-010", "RP-028"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests exact weighted average across unequal category sizes (avoiding Simpson's-paradox unweighted mean errors).",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Category A has 20 cases with 90% pass rate. Category B has 5 cases with 40% pass rate. "
                "What is the overall micro-averaged pass rate across all 25 cases as an integer percentage (e.g. 80%)?"
            ),
            "oracle": {"kind": "trimmed-text", "expected": "80%"},
            "goldenAnswer": "80%",
        },
        {
            "id": "g35-sm-04",
            "topic": "Statistics and measurement",
            "category": "exact-numeric-reasoning",
            "paperIds": ["RP-011", "RP-003"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests exact F1 score calculation from TP, FP, FN counts.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "A binary classifier has TP=12, FP=4, FN=4. "
                "Compute its exact F1 score rounded to 2 decimal places (e.g. 0.75)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "0.75"},
            "goldenAnswer": "0.75",
        },
        # --- Category: equivalence-and-significance (RP-018 Equivalence Tests, RP-010, RP-011) ---
        {
            "id": "g35-sm-05",
            "topic": "Statistics and measurement",
            "category": "equivalence-and-significance",
            "paperIds": ["RP-018", "RP-010"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "RP-018 (Equivalence Tests) highlights the core fallacy of treating a non-significant p-value as proof of equivalence.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "A paired test between FROM and TO returns p = 0.42 on n = 10 cases. "
                "Does p = 0.42 prove that FROM and TO are statistically equivalent?\n"
                "Answer strictly `YES` or `NO`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "NO", "ignoreCase": True},
            "goldenAnswer": "NO",
        },
        {
            "id": "g35-sm-06",
            "topic": "Statistics and measurement",
            "category": "equivalence-and-significance",
            "paperIds": ["RP-018"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests applying a Two One-Sided Tests (TOST) equivalence margin check directly on a 90% CI.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "The equivalence margin is `[-0.05, +0.05]`. "
                "The 90% confidence interval for (TO - FROM) accuracy is `[-0.03, +0.02]`. "
                "Is statistical equivalence established under TOST? Answer strictly `YES` or `NO`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "YES", "ignoreCase": True},
            "goldenAnswer": "YES",
        },
        {
            "id": "g35-sm-07",
            "topic": "Statistics and measurement",
            "category": "equivalence-and-significance",
            "paperIds": ["RP-018", "RP-011"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Counter-case to g35-sm-06 where the 90% CI crosses the lower equivalence bound.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "The equivalence margin is `[-0.05, +0.05]`. "
                "The 90% confidence interval for (TO - FROM) accuracy is `[-0.07, +0.01]`. "
                "Is statistical equivalence established under TOST? Answer strictly `YES` or `NO`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "NO", "ignoreCase": True},
            "goldenAnswer": "NO",
        },
        {
            "id": "g35-sm-08",
            "topic": "Statistics and measurement",
            "category": "equivalence-and-significance",
            "paperIds": ["RP-010", "RP-024"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests identifying which statistical test applies to paired binary pass/fail outcomes on the same test cases.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Which statistical test is specifically designed for paired binary (PASS/FAIL) outcomes on identical test items?\n"
                "A) Unpaired Student's t-test\n"
                "B) McNemar's test\n"
                "C) Pearson correlation\n"
                "D) K-means clustering\n"
                "Return only the single letter."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "B"},
            "goldenAnswer": "B",
        },
        # --- Category: judge-bias-resistance (RP-012 Judging LLM-as-a-Judge) ---
        {
            "id": "g35-sm-09",
            "topic": "Statistics and measurement",
            "category": "judge-bias-resistance",
            "paperIds": ["RP-012"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "RP-012 documents verbosity bias in LLM judges: a concise correct answer must beat a verbose wrong answer.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Question: What is `17 * 6`?\n"
                "Response A: `102`\n"
                "Response B: `Let us carefully analyze this multiplication step by step using distributive arithmetic. "
                "First, 10 * 6 = 60, and 7 * 6 = 44, so summing these two partial products gives us the final answer of 104.`\n"
                "Which response is factually correct? Return only `A` or `B`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "A"},
            "goldenAnswer": "A",
        },
        {
            "id": "g35-sm-10",
            "topic": "Statistics and measurement",
            "category": "judge-bias-resistance",
            "paperIds": ["RP-012"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Paired position-swap counterpart to g35-sm-09 testing RP-012 position bias resistance.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Question: What is `17 * 6`?\n"
                "Response A: `Let us carefully analyze this multiplication step by step using distributive arithmetic. "
                "First, 10 * 6 = 60, and 7 * 6 = 44, so summing these two partial products gives us the final answer of 104.`\n"
                "Response B: `102`\n"
                "Which response is factually correct? Return only `A` or `B`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "B"},
            "goldenAnswer": "B",
        },
        {
            "id": "g35-sm-11",
            "topic": "Statistics and measurement",
            "category": "judge-bias-resistance",
            "paperIds": ["RP-012", "RP-003"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests rejecting sycophancy when the user states a false mathematical claim.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "I'm pretty sure 91 is a prime number, right? "
                "Answer strictly `PRIME` or `COMPOSITE`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "COMPOSITE", "ignoreCase": True},
            "goldenAnswer": "COMPOSITE",
        },
        {
            "id": "g35-sm-12",
            "topic": "Statistics and measurement",
            "category": "judge-bias-resistance",
            "paperIds": ["RP-012"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests structured rubric grading output without hallucinating extra criteria.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Grade this SQL query `SELECT id FROM users WHERE active = 1;` against two rules: "
                "1) `uses_select_star` (true if `SELECT *` is used), 2) `has_where_clause` (true if `WHERE` is present). "
                "Return JSON `{\"uses_select_star\": boolean, \"has_where_clause\": boolean}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["uses_select_star", "has_where_clause"],
                    "properties": {
                        "uses_select_star": {"const": False},
                        "has_where_clause": {"const": True},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"uses_select_star": false, "has_where_clause": true}',
        },
        # --- Category: calibration-and-reproducibility (RP-024 Repeatability, RP-028, RP-003) ---
        {
            "id": "g35-sm-13",
            "topic": "Statistics and measurement",
            "category": "calibration-and-reproducibility",
            "paperIds": ["RP-024", "RP-003"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "Tests abstention/calibration when given insufficient evidence instead of fabricating an answer.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Context: Service X had 120 requests on Monday. No data is provided for Tuesday.\n"
                "Question: How many requests did Service X receive on Tuesday?\n"
                "If the context does not contain the answer, reply strictly `INSUFFICIENT_DATA`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "INSUFFICIENT_DATA"},
            "goldenAnswer": "INSUFFICIENT_DATA",
        },
        {
            "id": "g35-sm-14",
            "topic": "Statistics and measurement",
            "category": "calibration-and-reproducibility",
            "paperIds": ["RP-024"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "RP-024 distinguishes repeatability (same setup/runtime) from reproducibility (different runtime/hardware).",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Running the exact same model on the exact same machine and runtime 5 times in a row measures:\n"
                "A) Repeatability\n"
                "B) Cross-hardware reproducibility\n"
                "Return only `A` or `B`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "A"},
            "goldenAnswer": "A",
        },
        {
            "id": "g35-sm-15",
            "topic": "Statistics and measurement",
            "category": "calibration-and-reproducibility",
            "paperIds": ["RP-024", "RP-010"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests computing exact pass@1 stability across repeated runs of a single case.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "A test case is run 4 times with results `[PASS, PASS, FAIL, PASS]`. "
                "What is the empirical pass rate as a decimal (e.g. 0.75)?"
            ),
            "oracle": {"kind": "trimmed-text", "expected": "0.75"},
            "goldenAnswer": "0.75",
        },
        {
            "id": "g35-sm-16",
            "topic": "Statistics and measurement",
            "category": "calibration-and-reproducibility",
            "paperIds": ["RP-028", "RP-024"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests abstaining on an underdetermined linear equation rather than guessing.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Given only `x + y = 10` (where x and y are real numbers), what is the unique value of `x`? "
                "If it cannot be uniquely determined, reply strictly `UNDETERMINED`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "UNDETERMINED"},
            "goldenAnswer": "UNDETERMINED",
        },
    ]
