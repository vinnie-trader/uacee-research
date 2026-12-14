"""GENESIS-35 Unified Version 1.0 deterministic question bank modules (108 cases)."""

from . import (
    topic_agent_eval,
    topic_benchmark_design,
    topic_runtime_efficiency,
    topic_security,
    topic_software_testing,
    topic_statistics,
    topic_uacee_core_baseline,
)


def load_all_questions() -> list[dict]:
    genesis_new = (
        topic_software_testing.get_questions()
        + topic_benchmark_design.get_questions()
        + topic_statistics.get_questions()
        + topic_agent_eval.get_questions()
        + topic_security.get_questions()
        + topic_runtime_efficiency.get_questions()
    )
    for q in genesis_new:
        q.setdefault("origin", "genesis-35")
    core_baseline = topic_uacee_core_baseline.get_questions()
    return genesis_new + core_baseline
