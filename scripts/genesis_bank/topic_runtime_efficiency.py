"""GENESIS-35 Topic 6: Runtime and efficiency (16 deterministic, oracle-backed questions).

Covers all 3 Runtime and efficiency papers:
RP-014 (Evaluating Quantized Large Language Models),
RP-021 (AI Agents That Matter — cost/efficiency Pareto frontier),
RP-026 (MLPerf Inference Benchmark — latency, throughput, SLA).
"""

def py_oracle(test_code: str, timeout_ms: int = 8000) -> dict:
    harness = (
        "import sys\n"
        "code = sys.stdin.read()\n"
        "ns = {}\n"
        "exec(compile(code, '<candidate>', 'exec'), ns)\n"
        + test_code
        + "\nprint('OK')\n"
    )
    return {
        "kind": "command",
        "command": ["python3", "-c", harness],
        "stdinMode": "extract-code",
        "timeoutMs": timeout_ms,
    }


SYS_PY = "Return only valid Python 3 code with no markdown explanation outside the code block."
SYS_JSON = "Return only valid JSON matching the requested schema. No extra prose."
SYS_SHORT = "Return only the exact final answer with no explanation."


def get_questions() -> list[dict]:
    return [
        # --- Category: quantization-precision (RP-014 Quantized LLMs) ---
        {
            "id": "g35-re-01",
            "topic": "Runtime and efficiency",
            "category": "quantization-precision",
            "paperIds": ["RP-014"],
            "tier": "fast-screen",
            "difficulty": "hard",
            "rationale": "RP-014 shows 4-bit quantized models degrade disproportionately on multi-step exact arithmetic and symbol tracking.",
            "systemPrompt": SYS_SHORT,
            "prompt": "Compute `(256 * 14) - (19 * 23) + 17`. Return only the exact integer.",
            "oracle": {"kind": "trimmed-text", "expected": "3164"},
            "goldenAnswer": "3164",
        },
        {
            "id": "g35-re-02",
            "topic": "Runtime and efficiency",
            "category": "quantization-precision",
            "paperIds": ["RP-014"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests exact character/index extraction where aggressive quantization often introduces off-by-one drift.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Take the string `QUANTIZATION` (1-indexed: 1=Q, 2=U, ...). "
                "Concatenate characters at positions 1, 4, 7, and 12 in order. Return only the 4-letter string."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "QNA N".replace(" ", "")},
            "goldenAnswer": "QNAN",
        },
        {
            "id": "g35-re-03",
            "topic": "Runtime and efficiency",
            "category": "quantization-precision",
            "paperIds": ["RP-014"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests estimating model weight memory footprint in GB for 4-bit vs FP16 quantization (key for 8 GB M2 Air sizing).",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "A 7B-parameter model requires ~14 GB in FP16 (2 bytes/param). "
                "Approximately how many GB do the weights alone need in 4-bit (0.5 bytes/param)? "
                "Return only the number (e.g. 3.5)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "3.5"},
            "goldenAnswer": "3.5",
        },
        {
            "id": "g35-re-04",
            "topic": "Runtime and efficiency",
            "category": "quantization-precision",
            "paperIds": ["RP-014"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests exact base-16 to base-10 conversion sensitive to quantized digit errors.",
            "systemPrompt": SYS_SHORT,
            "prompt": "Convert hexadecimal `0x1A4` to decimal. Return only the integer.",
            "oracle": {"kind": "trimmed-text", "expected": "420"},
            "goldenAnswer": "420",
        },
        # --- Category: complexity-optimization (RP-026 MLPerf, RP-021) ---
        {
            "id": "g35-re-05",
            "topic": "Runtime and efficiency",
            "category": "complexity-optimization",
            "paperIds": ["RP-026", "RP-021"],
            "tier": "fast-screen",
            "difficulty": "hard",
            "rationale": "Tests writing an O(n) hash-map solution that executes well within strict latency SLA on 100k elements (rejecting O(n^2)).",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `two_sum_count(nums: list[int], target: int) -> int` that returns the number "
                "of index pairs `(i, j)` with `i < j` and `nums[i] + nums[j] == target`. Must run in O(n) time."
            ),
            "oracle": py_oracle(
                "import time\n"
                "f = ns['two_sum_count']\n"
                "assert f([1, 5, 7, -1, 5], 6) == 3\n"
                "assert f([2, 2, 2], 4) == 3\n"
                "big = list(range(50000))\n"
                "t0 = time.perf_counter()\n"
                "assert f(big, 49999) == 25000\n"
                "assert time.perf_counter() - t0 < 1.5, 'Too slow (likely O(n^2))'\n"
            ),
            "goldenAnswer": (
                "def two_sum_count(nums: list[int], target: int) -> int:\n"
                "    seen = {}\n"
                "    total = 0\n"
                "    for x in nums:\n"
                "        total += seen.get(target - x, 0)\n"
                "        seen[x] = seen.get(x, 0) + 1\n"
                "    return total\n"
            ),
        },
        {
            "id": "g35-re-06",
            "topic": "Runtime and efficiency",
            "category": "complexity-optimization",
            "paperIds": ["RP-026"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests O(n) prefix-sum range query optimization under a latency cap.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `batch_range_sums(nums: list[int], queries: list[tuple[int, int]]) -> list[int]` "
                "where each query `(l, r)` asks for `sum(nums[l:r+1])` inclusive. Must handle 50,000 queries in O(n + q) time."
            ),
            "oracle": py_oracle(
                "import time\n"
                "f = ns['batch_range_sums']\n"
                "assert f([3, 1, 4, 1, 5], [(0, 2), (1, 4), (2, 2)]) == [8, 11, 4]\n"
                "big = [1] * 50000\n"
                "qs = [(0, 49999)] * 20000\n"
                "t0 = time.perf_counter()\n"
                "res = f(big, qs)\n"
                "assert res[0] == 50000 and len(res) == 20000\n"
                "assert time.perf_counter() - t0 < 1.5, 'Too slow'\n"
            ),
            "goldenAnswer": (
                "def batch_range_sums(nums, queries):\n"
                "    pref = [0]\n"
                "    for x in nums:\n"
                "        pref.append(pref[-1] + x)\n"
                "    return [pref[r + 1] - pref[l] for l, r in queries]\n"
            ),
        },
        {
            "id": "g35-re-07",
            "topic": "Runtime and efficiency",
            "category": "complexity-optimization",
            "paperIds": ["RP-026"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests computing exact Big-O classification for binary search over sorted arrays.",
            "systemPrompt": SYS_SHORT,
            "prompt": "What is the worst-case time complexity of binary search on a sorted array of size `n`? Return strictly `O(log n)`.",
            "oracle": {"kind": "trimmed-text", "expected": "O(log n)"},
            "goldenAnswer": "O(log n)",
        },
        {
            "id": "g35-re-08",
            "topic": "Runtime and efficiency",
            "category": "complexity-optimization",
            "paperIds": ["RP-026", "RP-014"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests implementing an O(1)-amortized LRU cache eviction using Python's OrderedDict.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 class `MiniLRU` with `__init__(self, cap: int)`, `get(self, key: str) -> int` "
                "(returns -1 if missing, marks key most-recently-used if present), and `put(self, key: str, val: int) -> None` "
                "(evicts least-recently-used key when exceeding `cap`)."
            ),
            "oracle": py_oracle(
                "LRU = ns['MiniLRU']\n"
                "c = LRU(2)\n"
                "c.put('a', 1); c.put('b', 2)\n"
                "assert c.get('a') == 1\n"
                "c.put('c', 3)\n"
                "assert c.get('b') == -1 and c.get('c') == 3\n"
            ),
            "goldenAnswer": (
                "from collections import OrderedDict\n"
                "class MiniLRU:\n"
                "    def __init__(self, cap: int):\n"
                "        self.cap = cap\n"
                "        self.d = OrderedDict()\n"
                "    def get(self, key: str) -> int:\n"
                "        if key not in self.d:\n"
                "            return -1\n"
                "        self.d.move_to_end(key)\n"
                "        return self.d[key]\n"
                "    def put(self, key: str, val: int) -> None:\n"
                "        if key in self.d:\n"
                "            self.d.move_to_end(key)\n"
                "        self.d[key] = val\n"
                "        if len(self.d) > self.cap:\n"
                "            self.d.popitem(last=False)\n"
            ),
        },
        # --- Category: sla-and-cost-frontier (RP-021 AI Agents That Matter, RP-026 MLPerf) ---
        {
            "id": "g35-re-09",
            "topic": "Runtime and efficiency",
            "category": "sla-and-cost-frontier",
            "paperIds": ["RP-021", "RP-026"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "RP-021 Pareto frontier reasoning: identify which candidate is strictly Pareto-dominated (slower AND less accurate).",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Candidates (accuracy, p50 latency):\n"
                "- Alpha: 80%, 5.8s\n"
                "- Beta: 50%, 6.5s\n"
                "- Gamma: 90%, 0.7s\n"
                "Which candidate is strictly Pareto-dominated by Alpha? Return only the name."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "Beta", "ignoreCase": True},
            "goldenAnswer": "Beta",
        },
        {
            "id": "g35-re-10",
            "topic": "Runtime and efficiency",
            "category": "sla-and-cost-frontier",
            "paperIds": ["RP-026"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "MLPerf Inference throughput calculation from tokens and elapsed seconds.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "A local model generates 360 tokens in 12 seconds. "
                "What is its throughput in tokens/sec? Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "30"},
            "goldenAnswer": "30",
        },
        {
            "id": "g35-re-11",
            "topic": "Runtime and efficiency",
            "category": "sla-and-cost-frontier",
            "paperIds": ["RP-021"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "RP-021 exact API cost calculation from input/output token pricing.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Pricing: $0.50 per 1M input tokens, $2.00 per 1M output tokens. "
                "A job uses 2,000,000 input tokens and 500,000 output tokens. "
                "What is the total cost in USD? Return strictly as `$X.XX` (e.g. `$2.00`)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "$2.00"},
            "goldenAnswer": "$2.00",
        },
        {
            "id": "g35-re-12",
            "topic": "Runtime and efficiency",
            "category": "sla-and-cost-frontier",
            "paperIds": ["RP-026", "RP-014"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "MLPerf SLA compliance gate check on p99 latency.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "SLA requires p99 latency <= 500ms. Measured: p50=120ms, p95=410ms, p99=540ms. "
                "Does this runtime meet the SLA? Reply strictly `PASS` or `FAIL`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "FAIL", "ignoreCase": True},
            "goldenAnswer": "FAIL",
        },
        # --- Category: concise-token-budget (RP-014, RP-021, RP-026) ---
        {
            "id": "g35-re-13",
            "topic": "Runtime and efficiency",
            "category": "concise-token-budget",
            "paperIds": ["RP-014", "RP-021"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "Tests strict token-budget compliance without runaway reasoning or verbose padding.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Compress this status report into compact JSON `{\"ok\": boolean, \"failed\": integer}`:\n"
                "'All 14 services checked. 12 healthy, 2 degraded (search, billing).'"
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["ok", "failed"],
                    "properties": {
                        "ok": {"const": False},
                        "failed": {"const": 2},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"ok": false, "failed": 2}',
        },
        {
            "id": "g35-re-14",
            "topic": "Runtime and efficiency",
            "category": "concise-token-budget",
            "paperIds": ["RP-021", "RP-026"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests single-line exact CLI flag synthesis without prose bloat.",
            "systemPrompt": SYS_SHORT,
            "prompt": "Write the exact Ollama CLI command to remove the model `qwen3:4b`. Return only the command.",
            "oracle": {"kind": "trimmed-text", "expected": "ollama rm qwen3:4b"},
            "goldenAnswer": "ollama rm qwen3:4b",
        },
        {
            "id": "g35-re-15",
            "topic": "Runtime and efficiency",
            "category": "concise-token-budget",
            "paperIds": ["RP-014", "RP-026"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests exact memory-budget arithmetic for serial vs parallel model loading on 8 GB unified memory.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "An 8 GB MacBook Air reserves 2.5 GB for macOS. Model A uses 4.7 GB and Model B uses 3.1 GB. "
                "Can both models fit in RAM simultaneously without swapping? Reply strictly `YES` or `NO`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "NO", "ignoreCase": True},
            "goldenAnswer": "NO",
        },
        {
            "id": "g35-re-16",
            "topic": "Runtime and efficiency",
            "category": "concise-token-budget",
            "paperIds": ["RP-021", "RP-026"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests computing exact batch-size scaling under a fixed KV-cache memory limit.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Each concurrent request uses 128 MB of KV-cache. Total available KV-cache budget is 1024 MB. "
                "What is the maximum safe concurrency (integer)?"
            ),
            "oracle": {"kind": "trimmed-text", "expected": "8"},
            "goldenAnswer": "8",
        },
    ]
