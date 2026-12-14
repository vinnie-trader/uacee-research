"""Build or check the eight-request research plan offline from the signed Mac baseline."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "experiments/operand-swaps"
PRIOR = Path("output/evidence/scrum-43-live-repeat-preparation-2026-11-30/revision-05")
RUN_ID = "e6d0bce2-b830-4ed1-82df-bf40e3c2a264"
ORDER = (("addition", "original"), ("multiplication", "swapped"),
         ("addition", "swapped"), ("multiplication", "original"))
SOURCES = {
    "pairs": ("experiments/operand-swaps/pairs.json", "2106cbbe5ecdf3193c2b2f1e9ba8614c268e8a4a838eba47db9c6da849386a68"),
    "scorer": ("scripts/score_operand_swaps.py", "342ef4349540966e59bab60ff34f84bc036345b31e83450fbc6158560caa6a28"),
    "workload": ("examples/chronos/scrum-8-v1.json", "4760e74782bd88cd98fb1f3c5b9595e042f9dea7339ec3d4b2628ccca47e2ccd"),
    "renderings": ("examples/chronos/scrum-8-rendered-v1.json", "ce5075b4f8bd131a5c64d935784ee96e9b802e41a36e2cf0b84fb712856b4889"),
    "priorPlan": (str(PRIOR / "live-plan.json"), "eab1d890483c1a6607ffbca7f040119855a24fa6ec371d9c47e003a821423a70"),
    "priorEvidence": (str(PRIOR / "run-archive/live-evidence.json"), "f7901d5239dc756060d5944a88cf50a4db6399a10f4fa07ece925c8e902b4826"),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    result = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def build(core):
    data = {}
    for key, (relative, sha) in SOURCES.items():
        root = ROOT if key in ("pairs", "scorer") else core
        raw = (root / relative).read_bytes()
        require(digest(raw) == sha, f"Source changed: {relative}")
        if key != "scorer":
            data[key] = json.loads(raw)
    pairs = {p["case"]: p for p in data["pairs"]["pairs"]}
    templates = {r["id"]: r for r in data["renderings"]["cases"]}
    previous = data["priorEvidence"]["result"]
    require(previous["status"] == "COMPLETE", "Incomplete reference run")
    slots = []
    for backend in ("GGUF", "MLX"):
        for case, orientation in ORDER:
            p, template = pairs[case], templates[case]
            base = p["original"]
            require(template["prompt"].count(base) == 1, "Ambiguous substitution in rendered prompt")
            rendered = template["prompt"].replace(base, p[orientation])
            config = data["workload"]["configurations"][backend]["request"]
            prior = [r["observation"]["runtime"]["requestPayload"] for r in previous["records"]
                     if r["attempt"]["backend"] == backend and r["attempt"]["caseId"] == case
                     and r["outcome"] == "RECORDED" and r["observation"]["terminal"] == "STOP"]
            require(len(prior) == 3 and len(set(prior)) == 1 and prior[0].count(base) == 1,
                    "Historical request bytes missing or inconsistent")
            body = prior[0].replace(base, p[orientation])
            if backend == "GGUF":
                require(prior[0] == template["ggufRequest"], "GGUF template and signed receipt differ")
                expected = {"prompt": rendered, **config["settings"]}
            else:
                expected = {"prompt": rendered, "settings": config["settings"]}
            require(json.loads(body) == expected, "Request and pinned configuration differ")
            slots.append({
                "slot": len(slots) + 1, "backend": backend, "case": case, "orientation": orientation,
                "promptSha256": digest(rendered.encode()), "requestUtf8": body,
                "requestSha256": digest(body.encode())
            })
    previous_plan = data["priorPlan"]
    runtime = {key: pin for key, pin in previous_plan["pins"].items()
               if key.startswith(("GGUF:", "MLX:", "runtime-GGUF:", "runtime-MLX:"))
               or key in ("lms", "lmstudio", "infoPlist", "sdk", "node", "lockfile", "memoryProbe")}
    configurations = data["workload"]["configurations"]
    return {
        "schema": "rp016-research-run-plan-v1", "runId": RUN_ID, "protocol": data["pairs"]["id"],
        "purpose": "Descriptive comparison on two arithmetic pairs", "status": "prepared; execution pending",
        "host": previous_plan["host"], "ports": previous_plan["ports"], "maxRequests": 8,
        "requestsPerBackend": 4, "repeats": 1, "retries": 0, "warmupModelRequests": 0,
        "session": "One fresh load per backend, GGUF first. Each slot uses its own raw completion with no chat history.",
        "maxGrantMs": previous_plan["maxGrantMs"], "launchTimeoutMs": previous_plan["launchTimeoutMs"],
        "operator": previous_plan["operator"], "reviewer": previous_plan["reviewer"],
        "authority": "Separate Founder grant and PROGRESS-001 exception limited to this run and the final executable digest.",
        "stop": "Require three pressure level 1 readings five seconds apart before grant, and recheck before submission. Stop on critical (4) or unavailable pressure, authority or identity failure, ambiguous submission, invalid terminal, timeout, or unverified cleanup. Preserve missing slots; no replay.",
        "cleanup": "Unload the active backend, restore MLX preferences, verify both inference ports idle and no MLX worker; retain signed evidence and pause receipt.",
        "capture": "Bind each slot to run, backend, case, orientation, prompt and request digests, raw request, raw response or missing status, terminal status, stop reason, extracted answer, timing and process footprint.",
        "answerFields": {"GGUF": "Successful HTTP /completion JSON content, untrimmed, with valid stop and no truncation.",
                         "MLX": "SDK nonReasoningContent, untrimmed, recorded as final. Pin the SDK argument representation, not transport frames."},
        "scoring": "Apply the pinned offline scorer separately to the two backend files. Use null for a missing answer and retain its terminal status. Report all four scheduled answers and both pairs per backend.",
        "sources": {k: {"repo": "uacee-research" if k in ("pairs", "scorer") else "uacee-core",
                        "path": path, "sha256": sha} for k, (path, sha) in SOURCES.items()},
        "configurations": {k: {field: value for field, value in cfg.items() if field != "artifacts"}
                           for k, cfg in configurations.items()},
        "runtimePins": runtime, "slots": slots
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", type=Path, default=ROOT.parent / "uacee-core")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--print-plan", action="store_true")
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--audit-files", action="store_true")
    args = parser.parse_args()
    plan = build(args.core)
    encoded = (json.dumps(plan, ensure_ascii=False, indent=2) + "\n").encode()
    if args.print_plan:
        print(encoded.decode(), end="")
        return
    require((PILOT / "run-plan.json").read_bytes() == encoded, "Saved plan differs from reconstructed plan")
    if args.check:
        print(f"Verified {len(plan['slots'])} slots; SHA-256 {digest(encoded)}")
        return
    files = {}
    for name, pin in plan["runtimePins"].items():
        try:
            observed = file_digest(Path(pin["path"]))
            status = "matched" if observed == pin["sha256"] else "mismatch"
        except FileNotFoundError:
            observed, status = None, "missing"
        except OSError:
            observed, status = None, "unverified"
        files[name] = {"status": status, "observedSha256": observed}
    # A matching bundled CLI can help restore the historic pin; its install path is distinct.
    candidate = Path("/Applications/Bionic.app/Contents/Resources/app/.webpack-bionic/lms")
    recovery = {}
    if candidate.is_file():
        recovery["lms"] = {"path": str(candidate), "observedSha256": file_digest(candidate)}
        recovery["lms"]["matchesPin"] = recovery["lms"]["observedSha256"] == plan["runtimePins"]["lms"]["sha256"]
    print(json.dumps({"runId": RUN_ID, "planSha256": digest(encoded), "files": files,
                      "alternateLocalCopies": recovery}, indent=2))


if __name__ == "__main__":
    main()
