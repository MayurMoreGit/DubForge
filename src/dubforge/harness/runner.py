from dataclasses import asdict, dataclass
from pathlib import Path
from time import perf_counter
from ..providers.base import Providers
from ..evals.metrics import exact_match, word_error_rate

@dataclass(frozen=True)
class CaseResult:
    id: str
    exact: bool
    wer: float | None
    latency_ms: float
    error: str | None = None

def evaluate(cases: list[dict], providers: Providers) -> dict:
    """Translation fixtures and optional ASR audio fixtures. No paid API required for demo."""
    if not cases:
        raise ValueError("Empty evaluation dataset")
    results = []
    for case in cases:
        start = perf_counter()
        try:
            kind = case["kind"]
            if kind == "translation":
                actual = providers.translator.translate(case["text"], case["source"], case["target"])
            elif kind == "asr":
                actual = providers.transcriber.transcribe(Path(case["audio"]), case["source"])
            else:
                raise ValueError("Unsupported case kind")
            results.append(CaseResult(case["id"], exact_match(case["expected"], actual),
                word_error_rate(case["expected"], actual) if kind == "asr" else None,
                (perf_counter()-start)*1000))
        except Exception as exc:
            results.append(CaseResult(case["id"], False, None, (perf_counter()-start)*1000, type(exc).__name__))
    return {"total": len(results), "passed": sum(x.exact for x in results),
            "errors": sum(x.error is not None for x in results),
            "exact_match_rate": sum(x.exact for x in results)/len(results),
            "cases": [asdict(x) for x in results]}
