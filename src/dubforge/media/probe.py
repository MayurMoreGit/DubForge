import json
import math
from pathlib import Path
from ..models import MediaInfo
from ..errors import MediaError
from .runner import CommandRunner

def probe(path: Path, runner: CommandRunner) -> MediaInfo:
    raw = runner.run("ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path.resolve()))
    try:
        data = json.loads(raw)
        duration = float(data["format"]["duration"])
        kinds = {s["codec_type"] for s in data["streams"]}
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("non-positive duration")
    except (KeyError, TypeError, ValueError) as exc:
        raise MediaError("Missing or invalid media metadata") from exc
    return MediaInfo(duration, "audio" in kinds, "video" in kinds)
