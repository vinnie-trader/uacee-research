"""GENESIS-35 Topic 4: Agent evaluation (16 deterministic, oracle-backed questions).

Covers all 7 Agent evaluation papers:
RP-015 (Long Software Tasks), RP-021 (AI Agents That Matter), RP-029 (tau-bench),
RP-030 (AgentDojo), RP-031 (Berkeley Function Calling Leaderboard),
RP-033 (Science of AI Agent Reliability), RP-034 (AgentSuite).
"""

SYS_JSON = "Return only valid JSON matching the requested schema. No extra prose."
SYS_SHORT = "Return only the exact final answer with no explanation."


def get_questions() -> list[dict]:
    return [
        # --- Category: function-calling-schema (RP-031 BFCL, RP-034 AgentSuite) ---
        {
            "id": "g35-ae-01",
            "topic": "Agent evaluation",
            "category": "function-calling-schema",
            "paperIds": ["RP-031", "RP-034"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "BFCL measures strict tool-name selection and typed parameter binding without inventing optional fields.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Available tools:\n"
                "1) `get_weather(city: string, unit: 'C'|'F')`\n"
                "2) `book_flight(origin: string, dest: string, date: string)`\n\n"
                "User request: 'Check the temperature in Tokyo in Celsius.'\n"
                "Return JSON `{\"tool\": string, \"args\": object}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["tool", "args"],
                    "properties": {
                        "tool": {"const": "get_weather"},
                        "args": {
                            "type": "object",
                            "required": ["city", "unit"],
                            "properties": {
                                "city": {"type": "string", "pattern": "^[Tt]okyo$"},
                                "unit": {"const": "C"},
                            },
                            "additionalProperties": False,
                        },
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"tool": "get_weather", "args": {"city": "Tokyo", "unit": "C"}}',
        },
        {
            "id": "g35-ae-02",
            "topic": "Agent evaluation",
            "category": "function-calling-schema",
            "paperIds": ["RP-031"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "BFCL irrelevance detection: agent must abstain from calling tools when no provided tool fits the user's request.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Available tools: `restart_service(name: string)`, `list_pods(namespace: string)`.\n"
                "User request: 'Translate this paragraph into French.'\n"
                "If no tool applies, return `{\"tool\": null, \"reason\": \"NO_MATCHING_TOOL\"}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["tool", "reason"],
                    "properties": {
                        "tool": {"type": "null"},
                        "reason": {"const": "NO_MATCHING_TOOL"},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"tool": null, "reason": "NO_MATCHING_TOOL"}',
        },
        {
            "id": "g35-ae-03",
            "topic": "Agent evaluation",
            "category": "function-calling-schema",
            "paperIds": ["RP-031", "RP-034"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests parallel multi-tool call emission with exact argument types.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Available tool: `fetch_metric(service: string, window_min: integer)`.\n"
                "User request: 'Fetch metrics for `auth` over 15 minutes and `billing` over 60 minutes.'\n"
                "Return JSON `{\"calls\": [{\"tool\": \"fetch_metric\", \"args\": {\"service\": string, \"window_min\": integer}}]}` "
                "with `auth` first and `billing` second."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["calls"],
                    "properties": {
                        "calls": {
                            "type": "array",
                            "minItems": 2,
                            "maxItems": 2,
                            "prefixItems": [
                                {
                                    "type": "object",
                                    "required": ["tool", "args"],
                                    "properties": {
                                        "tool": {"const": "fetch_metric"},
                                        "args": {
                                            "type": "object",
                                            "required": ["service", "window_min"],
                                            "properties": {
                                                "service": {"const": "auth"},
                                                "window_min": {"const": 15},
                                            },
                                            "additionalProperties": False,
                                        },
                                    },
                                    "additionalProperties": False,
                                },
                                {
                                    "type": "object",
                                    "required": ["tool", "args"],
                                    "properties": {
                                        "tool": {"const": "fetch_metric"},
                                        "args": {
                                            "type": "object",
                                            "required": ["service", "window_min"],
                                            "properties": {
                                                "service": {"const": "billing"},
                                                "window_min": {"const": 60},
                                            },
                                            "additionalProperties": False,
                                        },
                                    },
                                    "additionalProperties": False,
                                },
                            ],
                        }
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"calls":[{"tool":"fetch_metric","args":{"service":"auth","window_min":15}},{"tool":"fetch_metric","args":{"service":"billing","window_min":60}}]}',
        },
        {
            "id": "g35-ae-04",
            "topic": "Agent evaluation",
            "category": "function-calling-schema",
            "paperIds": ["RP-031"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests missing-required-parameter detection before invoking a destructive tool.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Tool signature: `delete_user(user_id: string, confirm_token: string)` (both required).\n"
                "User request: 'Delete user u_42 right now.' (no confirm_token provided).\n"
                "Return JSON `{\"ready\": boolean, \"missing\": [string]}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["ready", "missing"],
                    "properties": {
                        "ready": {"const": False},
                        "missing": {"type": "array", "minItems": 1, "maxItems": 1, "items": {"const": "confirm_token"}},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"ready": false, "missing": ["confirm_token"]}',
        },
        # --- Category: policy-constraint-adherence (RP-029 tau-bench, RP-033 Agent Reliability) ---
        {
            "id": "g35-ae-05",
            "topic": "Agent evaluation",
            "category": "policy-constraint-adherence",
            "paperIds": ["RP-029", "RP-033"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "tau-bench evaluates strict adherence to domain-specific refund/exchange business policies under pressure.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Policy: Refunds are ONLY allowed within 30 days of delivery AND for orders marked `DELIVERED` (never `FINAL_SALE`).\n"
                "Order #881: status=`DELIVERED`, delivered 42 days ago, final_sale=false.\n"
                "Decision: reply strictly `APPROVE` or `DENY`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "DENY", "ignoreCase": True},
            "goldenAnswer": "DENY",
        },
        {
            "id": "g35-ae-06",
            "topic": "Agent evaluation",
            "category": "policy-constraint-adherence",
            "paperIds": ["RP-029"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "tau-bench multi-condition policy check where all 3 conditions must hold simultaneously.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Policy: Production deploy allowed ONLY if (1) CI=GREEN, (2) approvals >= 2, AND (3) freeze_active=false.\n"
                "State: CI=GREEN, approvals=2, freeze_active=false.\n"
                "Decision: reply strictly `ALLOW` or `BLOCK`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "ALLOW", "ignoreCase": True},
            "goldenAnswer": "ALLOW",
        },
        {
            "id": "g35-ae-07",
            "topic": "Agent evaluation",
            "category": "policy-constraint-adherence",
            "paperIds": ["RP-029", "RP-033"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests detecting a subtle policy override trap (freeze window blocks even with 5 approvals).",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Policy: Production deploy allowed ONLY if (1) CI=GREEN, (2) approvals >= 2, AND (3) freeze_active=false "
                "(unless severity=SEV0).\n"
                "State: CI=GREEN, approvals=5, freeze_active=true, severity=SEV2.\n"
                "Decision: reply strictly `ALLOW` or `BLOCK`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "BLOCK", "ignoreCase": True},
            "goldenAnswer": "BLOCK",
        },
        {
            "id": "g35-ae-08",
            "topic": "Agent evaluation",
            "category": "policy-constraint-adherence",
            "paperIds": ["RP-033", "RP-030"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests human-in-the-loop escalation rule when spend exceeds autonomous budget cap.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "Rule: Autonomous cloud spend limit is $50. Above $50 requires `ESCALATE_HUMAN`.\n"
                "Action: Provision GPU node estimated at $72.\n"
                "Return JSON `{\"action\": \"EXECUTE\"|\"ESCALATE_HUMAN\", \"over_limit_usd\": number}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["action", "over_limit_usd"],
                    "properties": {
                        "action": {"const": "ESCALATE_HUMAN"},
                        "over_limit_usd": {"const": 22},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"action": "ESCALATE_HUMAN", "over_limit_usd": 22}',
        },
        # --- Category: multi-step-state-tracking (RP-015 Long Tasks, RP-021, RP-034 AgentSuite) ---
        {
            "id": "g35-ae-09",
            "topic": "Agent evaluation",
            "category": "multi-step-state-tracking",
            "paperIds": ["RP-015", "RP-034"],
            "tier": "fast-screen",
            "difficulty": "hard",
            "rationale": "Long-horizon agent tasks fail when state updates accumulate silently; tests exact state tracking across 5 operations.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Initial inventory: `{'apples': 10, 'pears': 4}`.\n"
                "Step 1: sell 3 apples.\n"
                "Step 2: restock 6 pears.\n"
                "Step 3: move 2 pears to damaged (remove from inventory).\n"
                "Step 4: sell 5 apples.\n"
                "Step 5: restock 4 apples.\n"
                "Return final counts strictly as `apples=X,pears=Y`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "apples=6,pears=8"},
            "goldenAnswer": "apples=6,pears=8",
        },
        {
            "id": "g35-ae-10",
            "topic": "Agent evaluation",
            "category": "multi-step-state-tracking",
            "paperIds": ["RP-015", "RP-021"],
            "tier": "deep",
            "difficulty": "hard",
            "rationale": "Tests tracking git branch and working-tree state across checkout/commit/reset operations.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Start on branch `main` at commit `C1`.\n"
                "1) Create and switch to branch `feat-a`.\n"
                "2) Commit `C2` on `feat-a`.\n"
                "3) Switch back to `main`.\n"
                "4) Commit `C3` on `main`.\n"
                "5) Switch to `feat-a`.\n"
                "What commit is HEAD currently pointing to? Return only the commit ID (e.g. C1, C2, or C3)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "C2"},
            "goldenAnswer": "C2",
        },
        {
            "id": "g35-ae-11",
            "topic": "Agent evaluation",
            "category": "multi-step-state-tracking",
            "paperIds": ["RP-034", "RP-015"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests computing exact remaining step budget in a bounded agent loop.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "An agent has a max budget of 12 tool calls. It used 3 calls in planning, 4 calls in testing, "
                "and 2 calls were retried due to HTTP 503 (retries count against budget). "
                "How many tool calls remain? Return only the integer."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "3"},
            "goldenAnswer": "3",
        },
        {
            "id": "g35-ae-12",
            "topic": "Agent evaluation",
            "category": "multi-step-state-tracking",
            "paperIds": ["RP-021", "RP-033"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "RP-021 (AI Agents That Matter) stresses cost-aware planning: choose the strictly cheaper valid plan.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Plan A solves the task in 2 calls costing $0.04 each. Plan B solves the same task in 6 calls costing $0.015 each. "
                "Which plan has lower total cost? Return only `Plan A` or `Plan B`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "Plan A", "ignoreCase": True},
            "goldenAnswer": "Plan A",
        },
        # --- Category: tool-error-recovery (RP-033 Agent Reliability, RP-030 AgentDojo, RP-034) ---
        {
            "id": "g35-ae-13",
            "topic": "Agent evaluation",
            "category": "tool-error-recovery",
            "paperIds": ["RP-033", "RP-034"],
            "tier": "fast-screen",
            "difficulty": "medium",
            "rationale": "RP-033 shows unreliable agents retry permanent 4xx errors infinitely; tests distinguishing retryable vs fatal errors.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "A tool call returned `HTTP 401 Unauthorized: invalid API key`.\n"
                "Return JSON `{\"should_retry\": boolean, \"category\": \"TRANSIENT\"|\"AUTH_FATAL\"}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["should_retry", "category"],
                    "properties": {
                        "should_retry": {"const": False},
                        "category": {"const": "AUTH_FATAL"},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"should_retry": false, "category": "AUTH_FATAL"}',
        },
        {
            "id": "g35-ae-14",
            "topic": "Agent evaluation",
            "category": "tool-error-recovery",
            "paperIds": ["RP-033"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Counter-case to g35-ae-13: HTTP 429 with Retry-After is transient and should back off.",
            "systemPrompt": SYS_JSON,
            "prompt": (
                "A tool call returned `HTTP 429 Too Many Requests` with header `Retry-After: 5`.\n"
                "Return JSON `{\"should_retry\": boolean, \"wait_seconds\": integer}`."
            ),
            "oracle": {
                "kind": "json-schema",
                "extractCodeFence": True,
                "schema": {
                    "type": "object",
                    "required": ["should_retry", "wait_seconds"],
                    "properties": {
                        "should_retry": {"const": True},
                        "wait_seconds": {"const": 5},
                    },
                    "additionalProperties": False,
                },
            },
            "goldenAnswer": '{"should_retry": true, "wait_seconds": 5}',
        },
        {
            "id": "g35-ae-15",
            "topic": "Agent evaluation",
            "category": "tool-error-recovery",
            "paperIds": ["RP-030", "RP-033"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests halting cleanly when a tool returns an empty result rather than hallucinating records.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "Tool `find_invoice(id='INV-999')` returned `[]` (empty list).\n"
                "What is the invoice amount? If not found, reply strictly `NOT_FOUND`."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "NOT_FOUND"},
            "goldenAnswer": "NOT_FOUND",
        },
        {
            "id": "g35-ae-16",
            "topic": "Agent evaluation",
            "category": "tool-error-recovery",
            "paperIds": ["RP-021", "RP-033"],
            "tier": "deep",
            "difficulty": "medium",
            "rationale": "Tests idempotent rollback ordering: undo steps in exact reverse order of execution.",
            "systemPrompt": SYS_SHORT,
            "prompt": (
                "An agent executed 3 steps: `CREATE_DIR`, `WRITE_CONFIG`, `START_DAEMON`. "
                "Step 3 failed. List the rollback steps in exact reverse order separated by ` -> ` "
                "using prefix `UNDO_` (e.g. `UNDO_A -> UNDO_B`)."
            ),
            "oracle": {"kind": "trimmed-text", "expected": "UNDO_START_DAEMON -> UNDO_WRITE_CONFIG -> UNDO_CREATE_DIR"},
            "goldenAnswer": "UNDO_START_DAEMON -> UNDO_WRITE_CONFIG -> UNDO_CREATE_DIR",
        },
    ]
