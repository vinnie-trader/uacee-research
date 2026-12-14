"""Render the portable, offline paper register from its machine-readable record."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render():
    data = json.loads((ROOT / "library/genesis-35.json").read_text())
    template = (ROOT / "scripts/register.template.html").read_text()
    return template.replace("__REGISTER_JSON__", json.dumps(data, ensure_ascii=False).replace("<", r"\u003c"))


if __name__ == "__main__":
    (ROOT / "library/genesis-35.html").write_text(render())
