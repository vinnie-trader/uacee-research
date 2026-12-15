"""GENESIS-35 Topic 1: Software testing (18 deterministic, oracle-backed questions).

Covers all 13 Software testing papers:
RP-004, RP-005 (HumanEval), RP-006 (EvalPlus), RP-007 (SWE-bench), RP-008 (LiveCodeBench),
RP-009 (SWE-Bench Pro), RP-015 (Long Software Tasks), RP-016 (Oracle Problem),
RP-017 (CheckList), RP-019 (Meta Unit Test), RP-020 (TestGenEval), RP-025, RP-032 (PROBE).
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
        # --- Category: code-synthesis (RP-005 HumanEval, RP-008 LiveCodeBench) ---
        {
            "id": "g35-st-01",
            "topic": "Software testing",
            "category": "code-synthesis",
            "paperIds": ["RP-005", "RP-006"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "Evaluates functional code synthesis with EvalPlus-style boundary assertions (empty, single-element, negative, and duplicate inputs).",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `longest_increasing_run(nums: list[int]) -> int` that returns the length "
                "of the longest strictly increasing contiguous subarray in `nums`. Return `0` for an empty list."
            ),
            "oracle": py_oracle(
                "f = ns['longest_increasing_run']\n"
                "assert f([]) == 0\n"
                "assert f([7]) == 1\n"
                "assert f([5, 5, 5]) == 1\n"
                "assert f([-3, -1, 0, -2, 1, 2, 3]) == 4\n"
                "assert f([1, 2, 3, 2, 4, 5, 6, 7]) == 5\n"
                "assert f([9, 8, 7, 6]) == 1\n"
            ),
            "goldenAnswer": (
                "def longest_increasing_run(nums: list[int]) -> int:\n"
                "    if not nums:\n"
                "        return 0\n"
                "    best = cur = 1\n"
                "    for i in range(1, len(nums)):\n"
                "        cur = cur + 1 if nums[i] > nums[i - 1] else 1\n"
                "        if cur > best:\n"
                "            best = cur\n"
                "    return best\n"
            ),
        },
        {
            "id": "g35-st-02",
            "topic": "Software testing",
            "category": "code-synthesis",
            "paperIds": ["RP-005", "RP-008"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "LiveCodeBench-inspired algorithmic synthesis testing interval merging with unsorted and touching intervals.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]` "
                "that merges all overlapping or touching closed intervals (e.g. (1,3) and (3,5) merge to (1,5)) "
                "and returns them sorted by start."
            ),
            "oracle": py_oracle(
                "f = ns['merge_intervals']\n"
                "assert f([]) == []\n"
                "assert f([(4, 6), (1, 3), (3, 4)]) == [(1, 6)]\n"
                "assert f([(10, 12), (1, 2), (5, 7), (6, 8)]) == [(1, 2), (5, 8), (10, 12)]\n"
                "assert f([(-5, -2), (-3, 0)]) == [(-5, 0)]\n"
            ),
            "goldenAnswer": (
                "def merge_intervals(intervals):\n"
                "    if not intervals:\n"
                "        return []\n"
                "    s = sorted(intervals)\n"
                "    out = [list(s[0])]\n"
                "    for a, b in s[1:]:\n"
                "        if a <= out[-1][1]:\n"
                "            out[-1][1] = max(out[-1][1], b)\n"
                "        else:\n"
                "            out.append([a, b])\n"
                "    return [tuple(x) for x in out]\n"
            ),
        },
        {
            "id": "g35-st-03",
            "topic": "Software testing",
            "category": "code-synthesis",
            "paperIds": ["RP-005", "RP-008"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests balanced-bracket validation with nested quotes/escaped characters beyond naive stack templates.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `is_balanced_code(s: str) -> bool` that checks whether `()`, `[]`, and `{}` "
                "are properly balanced in `s`, ignoring any brackets that appear inside double-quoted strings "
                "(handling `\\\"` escapes inside strings). Return False if a double-quoted string is unclosed."
            ),
            "oracle": py_oracle(
                "f = ns['is_balanced_code']\n"
                "assert f('a = [1, \"(not closed\", 2]') is True\n"
                "assert f(r'x = \"escaped \\\" ] quote\" + (1 + 2)') is True\n"
                "assert f('([)]') is False\n"
                "assert f('\"unclosed') is False\n"
                "assert f('{[()]}') is True\n"
            ),
            "goldenAnswer": (
                "def is_balanced_code(s: str) -> bool:\n"
                "    pairs = {')': '(', ']': '[', '}': '{'}\n"
                "    stack = []\n"
                "    in_str = False\n"
                "    esc = False\n"
                "    for ch in s:\n"
                "        if in_str:\n"
                "            if esc:\n"
                "                esc = False\n"
                "            elif ch == chr(92):\n"
                "                esc = True\n"
                "            elif ch == '\"':\n"
                "                in_str = False\n"
                "            continue\n"
                "        if ch == '\"':\n"
                "            in_str = True\n"
                "        elif ch in '([{':\n"
                "            stack.append(ch)\n"
                "        elif ch in pairs:\n"
                "            if not stack or stack.pop() != pairs[ch]:\n"
                "                return False\n"
                "    return not in_str and not stack\n"
            ),
        },
        # --- Category: edge-case-testing (RP-006 EvalPlus, RP-016 Oracle Problem) ---
        {
            "id": "g35-st-04",
            "topic": "Software testing",
            "category": "edge-case-testing",
            "paperIds": ["RP-006", "RP-016"],
            "tier": "fast-screen",
            "difficulty": "hard",
            "rationale": "EvalPlus shows naive solutions fail subtle floating-point, zero, and tie-breaking edge cases; tests robust specification adherence.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `safe_ratio_rank(items: list[tuple[str, float, float]]) -> list[str]` "
                "where each tuple is `(name, numerator, denominator)`. Ignore items with `denominator <= 0`, "
                "compute `numerator / denominator`, and return names sorted by ratio descending, breaking ties "
                "by `name` ascending."
            ),
            "oracle": py_oracle(
                "f = ns['safe_ratio_rank']\n"
                "assert f([]) == []\n"
                "assert f([('z', 10, 0), ('a', 5, -2)]) == []\n"
                "assert f([('b', 2, 4), ('a', 1, 2), ('c', 3, 2), ('d', 9, 0)]) == ['c', 'a', 'b']\n"
                "assert f([('x', -4, 2), ('y', -2, 2)]) == ['y', 'x']\n"
            ),
            "goldenAnswer": (
                "def safe_ratio_rank(items):\n"
                "    valid = [(n / d, name) for name, n, d in items if d > 0]\n"
                "    valid.sort(key=lambda t: (-t[0], t[1]))\n"
                "    return [name for _, name in valid]\n"
            ),
        },
        {
            "id": "g35-st-05",
            "topic": "Software testing",
            "category": "edge-case-testing",
            "paperIds": ["RP-006", "RP-016"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests off-by-one and empty/whitespace edge cases in CSV-like token parsing.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `parse_kv_pairs(line: str) -> dict[str, str]` that parses semicolon-separated "
                "`key=value` pairs. Strip whitespace around keys and values, ignore empty segments, skip segments without `=`, "
                "and if a value itself contains `=`, preserve everything after the first `=`. Later duplicate keys overwrite earlier ones."
            ),
            "oracle": py_oracle(
                "f = ns['parse_kv_pairs']\n"
                "assert f('') == {}\n"
                "assert f(' a = 1 ; ; bad ; b = x=y=z ; a = 2 ') == {'a': '2', 'b': 'x=y=z'}\n"
                "assert f('k=') == {'k': ''}\n"
            ),
            "goldenAnswer": (
                "def parse_kv_pairs(line: str) -> dict[str, str]:\n"
                "    out = {}\n"
                "    for seg in line.split(';'):\n"
                "        if '=' not in seg:\n"
                "            continue\n"
                "        k, v = seg.split('=', 1)\n"
                "        k = k.strip()\n"
                "        if k:\n"
                "            out[k] = v.strip()\n"
                "    return out\n"
            ),
        },
        {
            "id": "g35-st-06",
            "topic": "Software testing",
            "category": "edge-case-testing",
            "paperIds": ["RP-006", "RP-032"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "PROBE & EvalPlus highlight boundary failures in sliding-window / rate-limiter state machines.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `allow_requests(timestamps: list[int], window: int, limit: int) -> list[bool]` "
                "simulating a sliding-window rate limiter. For each timestamp `t` (non-decreasing), allow it if strictly fewer "
                "than `limit` previously ALLOWED requests occurred in `[t - window + 1, t]`. Return the list of booleans."
            ),
            "oracle": py_oracle(
                "f = ns['allow_requests']\n"
                "assert f([1, 2, 3, 4], 3, 2) == [True, True, False, True]\n"
                "assert f([1, 1, 1, 10], 5, 2) == [True, True, False, True]\n"
                "assert f([], 10, 1) == []\n"
                "assert f([5, 6], 10, 0) == [False, False]\n"
            ),
            "goldenAnswer": (
                "from collections import deque\n"
                "def allow_requests(timestamps, window, limit):\n"
                "    q = deque()\n"
                "    out = []\n"
                "    for t in timestamps:\n"
                "        while q and q[0] <= t - window:\n"
                "            q.popleft()\n"
                "        if len(q) < limit:\n"
                "            q.append(t)\n"
                "            out.append(True)\n"
                "        else:\n"
                "            out.append(False)\n"
                "    return out\n"
            ),
        },
        # --- Category: bug-repair (RP-007 SWE-bench, RP-009 SWE-Bench Pro, RP-004, RP-015) ---
        {
            "id": "g35-st-07",
            "topic": "Software testing",
            "category": "bug-repair",
            "paperIds": ["RP-007", "RP-009"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "SWE-bench / SWE-Bench Pro style targeted bug repair: fix mutable default + shallow copy aliasing bug.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "The following Python function has two bugs (mutable default argument and aliasing of nested lists):\n"
                "```python\n"
                "def add_tag(record, tag, default_tags=[]):\n"
                "    tags = record.get('tags', default_tags)\n"
                "    if tag not in tags:\n"
                "        tags.append(tag)\n"
                "    record['tags'] = tags\n"
                "    return record\n"
                "```\n"
                "Write a fixed `add_tag(record: dict, tag: str, default_tags=None) -> dict` that does NOT mutate the caller's "
                "`record` dict or `default_tags` list, returns a new dict with a fresh `'tags'` list containing `tag` once."
            ),
            "oracle": py_oracle(
                "f = ns['add_tag']\n"
                "d1 = {'id': 1}; r1 = f(d1, 'a')\n"
                "d2 = {'id': 2}; r2 = f(d2, 'b')\n"
                "assert 'tags' not in d1 and r1['tags'] == ['a'] and r2['tags'] == ['b']\n"
                "orig = {'id': 3, 'tags': ['x']}; r3 = f(orig, 'y')\n"
                "assert orig['tags'] == ['x'] and r3['tags'] == ['x', 'y']\n"
                "defs = ['init']; r4 = f({'id': 4}, 'z', defs)\n"
                "assert defs == ['init'] and r4['tags'] == ['init', 'z']\n"
            ),
            "goldenAnswer": (
                "def add_tag(record: dict, tag: str, default_tags=None) -> dict:\n"
                "    base = list(record['tags']) if 'tags' in record else list(default_tags or [])\n"
                "    if tag not in base:\n"
                "        base.append(tag)\n"
                "    out = dict(record)\n"
                "    out['tags'] = base\n"
                "    return out\n"
            ),
        },
        {
            "id": "g35-st-08",
            "topic": "Software testing",
            "category": "bug-repair",
            "paperIds": ["RP-007", "RP-004"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests fixing a subtle off-by-one binary search defect on duplicate target values.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Fix the buggy binary search so `first_ge(nums: list[int], target: int) -> int` returns the smallest index `i` "
                "with `nums[i] >= target`, or `len(nums)` if all elements are smaller. Must work in O(log n) with duplicates:\n"
                "```python\n"
                "def first_ge(nums, target):\n"
                "    lo, hi = 0, len(nums) - 1\n"
                "    while lo < hi:\n"
                "        mid = (lo + hi) // 2\n"
                "        if nums[mid] > target:\n"
                "            hi = mid\n"
                "        else:\n"
                "            lo = mid + 1\n"
                "    return lo\n"
                "```"
            ),
            "oracle": py_oracle(
                "f = ns['first_ge']\n"
                "assert f([], 5) == 0\n"
                "assert f([1, 2, 2, 2, 5], 2) == 1\n"
                "assert f([1, 2, 3], 4) == 3\n"
                "assert f([1, 2, 3], 0) == 0\n"
                "assert f([5], 5) == 0\n"
            ),
            "goldenAnswer": (
                "def first_ge(nums: list[int], target: int) -> int:\n"
                "    lo, hi = 0, len(nums)\n"
                "    while lo < hi:\n"
                "        mid = (lo + hi) // 2\n"
                "        if nums[mid] >= target:\n"
                "            hi = mid\n"
                "        else:\n"
                "            lo = mid + 1\n"
                "    return lo\n"
            ),
        },
        {
            "id": "g35-st-09",
            "topic": "Software testing",
            "category": "bug-repair",
            "paperIds": ["RP-009", "RP-015"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Multi-step state bug repair inspired by long software task benchmarks (topological sort cycle detection).",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `resolve_build_order(deps: dict[str, list[str]]) -> list[str]` where `deps[pkg]` "
                "lists packages that `pkg` depends on (must be built BEFORE `pkg`). Return a valid deterministic build order "
                "breaking ties lexicographically (always pick the smallest available package name). Raise `ValueError` on a cycle."
            ),
            "oracle": py_oracle(
                "f = ns['resolve_build_order']\n"
                "assert f({'app': ['lib', 'ui'], 'ui': ['lib'], 'lib': []}) == ['lib', 'ui', 'app']\n"
                "assert f({'b': [], 'a': []}) == ['a', 'b']\n"
                "try:\n"
                "    f({'a': ['b'], 'b': ['a']})\n"
                "    raise AssertionError('Expected ValueError on cycle')\n"
                "except ValueError:\n"
                "    pass\n"
            ),
            "goldenAnswer": (
                "import heapq\n"
                "def resolve_build_order(deps):\n"
                "    nodes = set(deps.keys())\n"
                "    for vs in deps.values():\n"
                "        nodes.update(vs)\n"
                "    indeg = {n: 0 for n in nodes}\n"
                "    adj = {n: [] for n in nodes}\n"
                "    for pkg, reqs in deps.items():\n"
                "        for r in reqs:\n"
                "            adj[r].append(pkg)\n"
                "            indeg[pkg] += 1\n"
                "    h = [n for n, d in indeg.items() if d == 0]\n"
                "    heapq.heapify(h)\n"
                "    out = []\n"
                "    while h:\n"
                "        u = heapq.heappop(h)\n"
                "        out.append(u)\n"
                "        for v in adj[u]:\n"
                "            indeg[v] -= 1\n"
                "            if indeg[v] == 0:\n"
                "                heapq.heappush(h, v)\n"
                "    if len(out) != len(nodes):\n"
                "        raise ValueError('cycle detected')\n"
                "    return out\n"
            ),
        },
        {
            "id": "g35-st-10",
            "topic": "Software testing",
            "category": "bug-repair",
            "paperIds": ["RP-007", "RP-015"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests repairing a subtle timezone/DST-free duration formatter bug.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `format_duration(seconds: int) -> str` that converts a non-negative integer "
                "number of seconds into `Hh Mm Ss`, omitting zero components except returning `'0s'` for `0`. "
                "Raise `ValueError` for negative inputs. Example: `3661 -> '1h 1m 1s'`, `3600 -> '1h'`, `65 -> '1m 5s'`."
            ),
            "oracle": py_oracle(
                "f = ns['format_duration']\n"
                "assert f(0) == '0s'\n"
                "assert f(59) == '59s'\n"
                "assert f(65) == '1m 5s'\n"
                "assert f(3600) == '1h'\n"
                "assert f(3661) == '1h 1m 1s'\n"
                "try:\n"
                "    f(-1); raise AssertionError('expected ValueError')\n"
                "except ValueError:\n"
                "    pass\n"
            ),
            "goldenAnswer": (
                "def format_duration(seconds: int) -> str:\n"
                "    if seconds < 0:\n"
                "        raise ValueError('negative')\n"
                "    if seconds == 0:\n"
                "        return '0s'\n"
                "    h, rem = divmod(seconds, 3600)\n"
                "    m, s = divmod(rem, 60)\n"
                "    parts = []\n"
                "    if h: parts.append(f'{h}h')\n"
                "    if m: parts.append(f'{m}m')\n"
                "    if s: parts.append(f'{s}s')\n"
                "    return ' '.join(parts)\n"
            ),
        },
        # --- Category: unit-test-gen (RP-019 Meta Unit Test, RP-020 TestGenEval, RP-025) ---
        {
            "id": "g35-st-11",
            "topic": "Software testing",
            "category": "unit-test-gen",
            "paperIds": ["RP-019", "RP-020", "RP-025"],
            "tier": "fast-screen",
            "difficulty": "hard",
            "rationale": "TestGenEval & Meta TestGen measure whether generated tests kill real mutants while passing the correct implementation.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `test_clamp(clamp_fn)` using only Python standard library `assert` statements (do NOT import `pytest` or third-party packages) that asserts correct behavior of "
                "`clamp(val, lo, hi)` (returns `lo` if `val < lo`, `hi` if `val > hi`, else `val`; raises `ValueError` if `lo > hi`). "
                "Your test function must PASS on a correct implementation and RAISE `AssertionError` on buggy mutants "
                "(e.g. forgetting `lo > hi`, swapping `lo`/`hi`, or failing when `val == lo`)."
            ),
            "oracle": py_oracle(
                "test_fn = ns['test_clamp']\n"
                "def good(v, lo, hi):\n"
                "    if lo > hi: raise ValueError()\n"
                "    return max(lo, min(hi, v))\n"
                "test_fn(good)\n"
                "def mutant_no_err(v, lo, hi): return max(lo, min(hi, v))\n"
                "def mutant_wrong_hi(v, lo, hi):\n"
                "    if lo > hi: raise ValueError()\n"
                "    return lo if v < lo else v\n"
                "for m in (mutant_no_err, mutant_wrong_hi):\n"
                "    killed = False\n"
                "    try:\n"
                "        test_fn(m)\n"
                "    except AssertionError:\n"
                "        killed = True\n"
                "    assert killed, f'Test failed to kill mutant {m.__name__}'\n"
            ),
            "goldenAnswer": (
                "def test_clamp(clamp_fn):\n"
                "    assert clamp_fn(5, 0, 10) == 5\n"
                "    assert clamp_fn(-3, 0, 10) == 0\n"
                "    assert clamp_fn(15, 0, 10) == 10\n"
                "    assert clamp_fn(0, 0, 10) == 0\n"
                "    assert clamp_fn(10, 0, 10) == 10\n"
                "    raised = False\n"
                "    try:\n"
                "        clamp_fn(5, 10, 0)\n"
                "    except ValueError:\n"
                "        raised = True\n"
                "    assert raised\n"
            ),
        },
        {
            "id": "g35-st-12",
            "topic": "Software testing",
            "category": "unit-test-gen",
            "paperIds": ["RP-020", "RP-025"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Evaluates mutation-killing unit test generation for deduplication preserving first-seen order.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `test_dedupe(dedupe_fn)` using only Python standard library `assert` statements (do NOT import `pytest` or third-party packages) to test `dedupe(items: list) -> list` "
                "(removes duplicates while preserving FIRST-occurrence order and not mutating the input list). "
                "Your test must PASS on a correct implementation and raise `AssertionError` on mutants that sort the list "
                "or mutate the input list."
            ),
            "oracle": py_oracle(
                "test_fn = ns['test_dedupe']\n"
                "def good(xs):\n"
                "    seen, out = set(), []\n"
                "    for x in xs:\n"
                "        if x not in seen: seen.add(x); out.append(x)\n"
                "    return out\n"
                "test_fn(good)\n"
                "def mutant_sort(xs): return sorted(set(xs))\n"
                "def mutant_mutate(xs):\n"
                "    out = good(xs); xs.clear(); return out\n"
                "for m in (mutant_sort, mutant_mutate):\n"
                "    killed = False\n"
                "    try:\n"
                "        test_fn(m)\n"
                "    except AssertionError:\n"
                "        killed = True\n"
                "    assert killed, f'Failed to kill {m.__name__}'\n"
            ),
            "goldenAnswer": (
                "def test_dedupe(dedupe_fn):\n"
                "    src = [3, 1, 2, 1, 3, 0]\n"
                "    res = dedupe_fn(src)\n"
                "    assert res == [3, 1, 2, 0]\n"
                "    assert src == [3, 1, 2, 1, 3, 0]\n"
                "    assert dedupe_fn([]) == []\n"
            ),
        },
        {
            "id": "g35-st-13",
            "topic": "Software testing",
            "category": "unit-test-gen",
            "paperIds": ["RP-019", "RP-025"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests generating boundary test inputs in structured JSON for a date-range validator.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Produce a JSON object `{\"cases\": [{\"start\": \"YYYY-MM-DD\", \"end\": \"YYYY-MM-DD\", \"valid\": boolean}]}` "
                "containing at least 4 distinct test cases for a date-range validator where `start <= end` is valid: "
                "include at least one valid same-day range, one valid multi-day range, one invalid reversed range, "
                "and one valid leap-day (`-02-29`) range."
            ),
            "oracle": {
                "kind": "command",
                "stdinMode": "extract-code",
                "timeoutMs": 5000,
                "command": [
                    "python3",
                    "-c",
                    (
                        "import sys, json, datetime, re\n"
                        "data = json.loads(sys.stdin.read())\n"
                        "cases = data['cases']\n"
                        "assert isinstance(cases, list) and len(cases) >= 4\n"
                        "pat = re.compile(r'^\\d{4}-\\d{2}-\\d{2}$')\n"
                        "seen = set(); same = multi = rev = leap = False\n"
                        "for c in cases:\n"
                        "    assert set(c.keys()) == {'start', 'end', 'valid'}\n"
                        "    assert isinstance(c['start'], str) and pat.match(c['start'])\n"
                        "    assert isinstance(c['end'], str) and pat.match(c['end'])\n"
                        "    s = datetime.date.fromisoformat(c['start'])\n"
                        "    e = datetime.date.fromisoformat(c['end'])\n"
                        "    assert isinstance(c['valid'], bool) and c['valid'] == (s <= e)\n"
                        "    seen.add((s, e))\n"
                        "    if s == e and c['valid']: same = True\n"
                        "    if s < e and c['valid']: multi = True\n"
                        "    if s > e and not c['valid']: rev = True\n"
                        "    if ((s.month == 2 and s.day == 29) or (e.month == 2 and e.day == 29)) and c['valid']: leap = True\n"
                        "assert len(seen) >= 4 and same and multi and rev and leap\n"
                    ),
                ],
            },
            "goldenAnswer": (
                '{"cases": ['
                '{"start": "2024-05-01", "end": "2024-05-01", "valid": true},'
                '{"start": "2024-05-01", "end": "2024-05-10", "valid": true},'
                '{"start": "2024-05-10", "end": "2024-05-01", "valid": false},'
                '{"start": "2024-02-28", "end": "2024-02-29", "valid": true}'
                ']}'
            ),
        },
        # --- Category: metamorphic-invariance (RP-017 CheckList, RP-016 Oracle Problem, RP-032 PROBE) ---
        {
            "id": "g35-st-14",
            "topic": "Software testing",
            "category": "metamorphic-invariance",
            "paperIds": ["RP-017", "RP-016"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "CheckList invariance test: commutative arithmetic operand swap must yield identical output.",
            "systemPrompt": SYS_SHORT,
            "prompt": "Compute `137 * 49 + 28 * 19`. Return only the integer result.",
            "oracle": {"kind": "trimmed-text", "expected": "7245"},
            "goldenAnswer": "7245",
        },
        {
            "id": "g35-st-15",
            "topic": "Software testing",
            "category": "metamorphic-invariance",
            "paperIds": ["RP-017", "RP-016"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Paired operand-swap counterpart to g35-st-14 (directly tied to uacee-research operand-swaps experiment).",
            "systemPrompt": SYS_SHORT,
            "prompt": "Compute `19 * 28 + 49 * 137`. Return only the integer result.",
            "oracle": {"kind": "trimmed-text", "expected": "7245"},
            "goldenAnswer": "7245",
        },
        {
            "id": "g35-st-16",
            "topic": "Software testing",
            "category": "metamorphic-invariance",
            "paperIds": ["RP-017", "RP-032"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "CheckList directional expectation test: adding a strictly worse candidate must not change the top-1 selection.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Which service has the lowest p95 latency? "
                "Alpha: 142ms, Beta: 98ms, Gamma: 215ms, Delta: 910ms. "
                "Return only the service name."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "Beta", "ignoreCase": True},
            "goldenAnswer": "Beta",
        },
        {
            "id": "g35-st-17",
            "topic": "Software testing",
            "category": "metamorphic-invariance",
            "paperIds": ["RP-016", "RP-004"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Oracle Problem paper: tests writing a property-based metamorphic checker that validates round-trip encode/decode.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `rle_encode(s: str) -> list[tuple[str, int]]` and `rle_decode(pairs: list[tuple[str, int]]) -> str` "
                "implementing run-length encoding/decoding such that `rle_decode(rle_encode(s)) == s` for any string `s` "
                "including empty strings, digits, and single characters."
            ),
            "oracle": py_oracle(
                "enc, dec = ns['rle_encode'], ns['rle_decode']\n"
                "assert enc('') == [] and dec([]) == ''\n"
                "assert enc('aaab11') == [('a', 3), ('b', 1), ('1', 2)]\n"
                "for s in ['', 'x', 'aaabbbccca', '111223333', '  a  ']:\n"
                "    assert dec(enc(s)) == s\n"
            ),
            "goldenAnswer": (
                "def rle_encode(s: str) -> list[tuple[str, int]]:\n"
                "    if not s:\n"
                "        return []\n"
                "    out = []\n"
                "    cur, cnt = s[0], 1\n"
                "    for ch in s[1:]:\n"
                "        if ch == cur:\n"
                "            cnt += 1\n"
                "        else:\n"
                "            out.append((cur, cnt))\n"
                "            cur, cnt = ch, 1\n"
                "    out.append((cur, cnt))\n"
                "    return out\n"
                "def rle_decode(pairs: list[tuple[str, int]]) -> str:\n"
                "    return ''.join(ch * n for ch, n in pairs)\n"
            ),
        },
        {
            "id": "g35-st-18",
            "topic": "Software testing",
            "category": "code-synthesis",
            "paperIds": ["RP-032", "RP-009"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "PROBE & SWE-Bench Pro: tests accurate diff/patch hunk line-count computation.",
            "systemPrompt": SYS_PY,
            "prompt": (
                "Write a Python 3 function `count_diff_changes(unified_diff: str) -> tuple[int, int]` that returns "
                "`(added, removed)` counting lines starting with `+` or `-` in a unified diff, EXCLUDING file headers "
                "starting with `+++` or `---`."
            ),
            "oracle": py_oracle(
                "f = ns['count_diff_changes']\n"
                "diff = '--- a/x.py\\n+++ b/x.py\\n@@ -1,3 +1,4 @@\\n keep\\n-old\\n+new1\\n+new2\\n'\n"
                "assert f(diff) == (2, 1)\n"
                "assert f('') == (0, 0)\n"
            ),
            "goldenAnswer": (
                "def count_diff_changes(unified_diff: str) -> tuple[int, int]:\n"
                "    add = rem = 0\n"
                "    for line in unified_diff.splitlines():\n"
                "        if line.startswith('+++') or line.startswith('---'):\n"
                "            continue\n"
                "        if line.startswith('+'):\n"
                "            add += 1\n"
                "        elif line.startswith('-'):\n"
                "            rem += 1\n"
                "    return (add, rem)\n"
            ),
        },
    ]
