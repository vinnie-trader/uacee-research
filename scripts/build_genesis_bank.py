#!/usr/bin/env python3
"""Compile the GENESIS-35 Question Bank and UACEE v2 RunPlans from modular topic definitions."""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from genesis_bank import load_all_questions  # noqa: E402


def build_uacee_plan(plan_id: str, title: str, description: str, questions: list[dict]) -> dict:
    cases = []
    for q in questions:
        case = {
            "id": q["id"],
            "category": f"{q['topic']} :: {q['category']}",
            "prompt": q["prompt"],
            "oracle": q["oracle"],
        }
        if q.get("systemPrompt"):
            case["systemPrompt"] = q["systemPrompt"]
        cases.append(case)

    return {
        "schemaVersion": "2.0",
        "planId": plan_id,
        "title": title,
        "description": description,
        "from": {
            "id": "from-qwen35-4b-mlx",
            "label": "FROM · LM Studio Qwen 3.5 4B MLX",
            "provider": "openai-compatible",
            "baseUrl": "http://127.0.0.1:58369",
            "model": "qwen3.5-4b-mlx",
            "temperature": 0,
            "maxOutputTokens": 2048,
            "seed": 42,
            "timeoutMs": 120000,
            "hardware": {
                "label": "MacBook Air M2 (8 GB)",
                "runtime": "LM Studio",
                "quantization": "MLX 4-bit",
                "ramGb": 8,
            },
        },
        "to": {
            "id": "to-qwen25-coder-7b",
            "label": "TO · Ollama Qwen 2.5 Coder 7B",
            "provider": "ollama-native",
            "baseUrl": "http://127.0.0.1:11434",
            "model": "qwen2.5-coder:7b",
            "temperature": 0,
            "maxOutputTokens": 2048,
            "seed": 42,
            "timeoutMs": 120000,
            "hardware": {
                "label": "MacBook Air M2 (8 GB)",
                "runtime": "Ollama",
                "quantization": "Q4_K_M",
                "ramGb": 8,
            },
        },
        "execution": {
            "repetitions": 1,
            "serial": True,
        },
        "gates": {
            "minCorrectnessRate": 0.80,
            "minCompletionRate": 0.95,
            "maxRegressionCount": 2,
            "maxCorrectnessDrop": 0.05,
            "zeroSecurityRegressions": True,
            "equivalenceMargin": 0.05,
            "minRepeatabilityRate": 0.95,
        },
        "cases": cases,
    }


def main() -> None:
    genesis = json.loads((ROOT / "library" / "genesis-35.json").read_text(encoding="utf-8"))
    papers = genesis["papers"]
    paper_map = {p["id"]: p for p in papers}
    questions = load_all_questions()

    # Validate paper coverage and integrity
    referenced_papers: set[str] = set()
    for q in questions:
        for pid in q["paperIds"]:
            if pid not in paper_map:
                raise ValueError(f"Question {q['id']} references unknown paper {pid}")
            referenced_papers.add(pid)

    missing_papers = sorted(set(paper_map.keys()) - referenced_papers)
    if missing_papers:
        raise ValueError(f"GENESIS-35 papers not covered by any question: {missing_papers}")

    topic_counts = Counter(q["topic"] for q in questions)
    category_counts = Counter((q["topic"], q["category"]) for q in questions)
    oracle_counts = Counter(q["oracle"]["kind"] for q in questions)
    tier_counts = Counter(q["tier"] for q in questions)
    origin_counts = Counter(q.get("origin", "genesis-35") for q in questions)

    bank = {
        "schemaVersion": "1.0",
        "bankVersion": "v1.0-unified",
        "generatedAt": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "sourceRegister": "library/genesis-35.json",
        "stats": {
            "totalPapers": len(papers),
            "coveredPapers": len(referenced_papers),
            "totalTopics": len(topic_counts),
            "totalCategories": len(category_counts),
            "totalQuestions": len(questions),
            "fastScreenQuestions": tier_counts["fast-screen"],
            "deepQuestions": tier_counts["deep"],
            "originGenesis35": origin_counts["genesis-35"],
            "originUaceeCore": origin_counts["uacee-coding-v2"],
            "byTopic": dict(topic_counts),
            "byOracle": dict(oracle_counts),
        },
        "papers": [
            {
                "id": p["id"],
                "label": p["registerLabel"],
                "year": p.get("registerYear"),
                "topics": p.get("topics", []),
                "extractionTargets": p.get("extractionTargets", ""),
                "sourceUrl": p.get("sourceUrl", ""),
            }
            for p in papers
        ],
        "questions": questions,
    }

    bank_path = ROOT / "library" / "genesis-35-question-bank.json"
    bank_path.write_text(json.dumps(bank, indent=2) + "\n", encoding="utf-8")

    suites_dir = ROOT / "library" / "suites"
    suites_dir.mkdir(parents=True, exist_ok=True)

    fast_qs = [q for q in questions if q["tier"] == "fast-screen"]
    fast_plan = build_uacee_plan(
        plan_id="genesis-35-fast-screen-v2",
        title="GENESIS-35 Fast Screen Suite (24 Stratified Cases)",
        description="4 deterministic, oracle-backed cases per GENESIS-35 research topic (6 topics x 4 = 24 cases) sized for 3-5 min runs on 8 GB Apple Silicon.",
        questions=fast_qs,
    )
    (suites_dir / "genesis-35-fast-screen-v2.json").write_text(
        json.dumps(fast_plan, indent=2) + "\n", encoding="utf-8"
    )

    deep_plan = build_uacee_plan(
        plan_id="genesis-35-v1-unified-108",
        title="GENESIS-35 Unified Question Bank v1.0 (108 Deterministic Cases)",
        description="Single source of truth combining 98 GENESIS-35 research questions + 10 original UACEE Coding Suite v2 cases across all 35 papers and 6 research topics.",
        questions=questions,
    )
    (suites_dir / "genesis-35-v1-unified-108.json").write_text(
        json.dumps(deep_plan, indent=2) + "\n", encoding="utf-8"
    )
    # Remove superseded 98-case file if present
    old_deep = suites_dir / "genesis-35-deep-suite-v2.json"
    if old_deep.exists():
        old_deep.unlink()

    core_qs = [q for q in questions if q.get("origin") == "uacee-coding-v2"]
    core_plan = build_uacee_plan(
        plan_id="uacee-core-10-classified-v2",
        title="UACEE Core Baseline Suite (10 Cases · GENESIS-35 Classified)",
        description="Original 10 UACEE coding/JSON/reasoning/formatting cases classified into GENESIS-35 topics and papers.",
        questions=core_qs,
    )
    (suites_dir / "uacee-core-10-classified-v2.json").write_text(
        json.dumps(core_plan, indent=2) + "\n", encoding="utf-8"
    )

    print(f"[genesis-bank] Wrote {bank_path} ({len(questions)} unified questions, {len(referenced_papers)}/35 papers covered)")
    print(f"[genesis-bank] Wrote {suites_dir / 'genesis-35-fast-screen-v2.json'} ({len(fast_qs)} cases)")
    print(f"[genesis-bank] Wrote {suites_dir / 'uacee-core-10-classified-v2.json'} ({len(core_qs)} cases)")
    print(f"[genesis-bank] Wrote {suites_dir / 'genesis-35-v1-unified-108.json'} ({len(questions)} cases)")


if __name__ == "__main__":
    main()
