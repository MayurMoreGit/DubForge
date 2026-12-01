from importlib.resources import files
from pathlib import Path
import json

def load_cases(path: Path | None = None) -> list[dict]:
    resource = path if path else files("dubforge").joinpath("evals", "data", "smoke.json")
    cases = json.loads(resource.read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected nonempty JSON array")
    seen = set()
    for c in cases:
        if not isinstance(c, dict):
            raise ValueError("Each case must be an object")
        required = {"id", "kind", "source", "expected"}
        if c.get("kind") == "translation":
            required |= {"target", "text"}
        elif c.get("kind") == "asr":
            required.add("audio")
        else:
            raise ValueError("Unknown evaluation kind")
        if any(not isinstance(c.get(k), str) or not c[k] for k in required):
            raise ValueError("Missing or invalid evaluation fields")
        if c["id"] in seen:
            raise ValueError("Duplicate evaluation ID")
        seen.add(c["id"])
        if c["kind"] == "asr" and path:
            c["audio"] = str(path.parent / c["audio"])
    return cases
