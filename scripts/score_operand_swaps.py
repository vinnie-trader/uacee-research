"""Score one backend's four saved replies to the RP-016 operand-swap pilot."""
import argparse
import json
from pathlib import Path
import re

PLAN = Path(__file__).resolve().parents[1] / "experiments/operand-swaps/pairs.json"
SIDES = ("original", "swapped")


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"Duplicate JSON member {key!r}")
        fields[key] = value
    return fields


def integer_value(text):
    if text is None:
        return None
    token = text.strip()
    if not re.fullmatch(r"[+-]?[0-9]+", token):
        return None
    digits = token.lstrip("+-").lstrip("0") or "0"
    return "-" + digits if token.startswith("-") and digits != "0" else digits


def score(replies):
    plan = json.loads(PLAN.read_text(), object_pairs_hook=unique_fields)
    pairs = plan["pairs"]
    if not isinstance(replies, dict) or set(replies) != {pair["case"] for pair in pairs}:
        raise ValueError("Expected one entry per case in pairs.json")
    rows = []
    for pair in pairs:
        case = pair["case"]
        sides = replies[case]
        if not isinstance(sides, dict) or set(sides) != set(SIDES):
            raise ValueError(f"{case} requires original and swapped replies")
        texts = [sides[side] for side in SIDES]
        if any(text is not None and not isinstance(text, str) for text in texts):
            raise ValueError("Use raw reply strings, or null for a missing reply")
        left, right = map(integer_value, texts)
        comparable = left is not None and right is not None
        consistent = left == right if comparable else None
        rows.append({
            "case": case, "exact": {s: None if sides[s] is None else sides[s] == pair["expected"] for s in SIDES},
            "consistent": consistent,
            "consistentButNumericallyWrong": (consistent and left != pair["expected"]) if comparable else None,
        })
    exact = [outcome for row in rows for outcome in row["exact"].values()]
    return {
        "protocol": plan["id"], "scheduledAnswers": len(exact), "missingAnswers": exact.count(None),
        "exactlyCorrectAnswers": exact.count(True), "scheduledPairs": len(rows),
        "comparablePairs": sum(r["consistent"] is not None for r in rows),
        "consistentPairs": sum(r["consistent"] is True for r in rows),
        "consistentButNumericallyWrongPairs": sum(r["consistentButNumericallyWrong"] is True for r in rows),
        "pairs": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path)
    args = parser.parse_args()
    try:
        replies = json.loads(args.responses.read_text(), object_pairs_hook=unique_fields)
        print(json.dumps(score(replies), indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, str(error) + "\n")
