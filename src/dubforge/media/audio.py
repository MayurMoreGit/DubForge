import math
import wave
from pathlib import Path
from .runner import CommandRunner
from .probe import probe
from ..models import Segment
from ..errors import MediaError

RATE = 24000

def extract_segment(source: Path, segment: Segment, output: Path, runner: CommandRunner):
    runner.run("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(segment.start),
               "-i", str(source.resolve()), "-t", str(segment.duration), "-map", "0:a:0",
               "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(output.resolve()))

def tempo_filters(ratio: float) -> list[str]:
    if not math.isfinite(ratio) or ratio <= 0:
        raise MediaError("Invalid tempo ratio")
    filters = []
    while ratio > 2:
        filters.append("atempo=2.0")
        ratio /= 2
    while ratio < 0.5:
        filters.append("atempo=0.5")
        ratio *= 2
    if abs(ratio - 1) > 1e-8:
        filters.append(f"atempo={ratio:.9f}")
    return filters

def fit_audio(source: Path, output: Path, duration: float, runner: CommandRunner, *, frames: int | None = None):
    actual = probe(source, runner).duration
    # Do not slow short speech; pad with silence. Accelerate long speech without pitch shift.
    filters = tempo_filters(max(1, actual / duration))
    count = frames if frames is not None else round(duration * RATE)
    filters += ["apad", f"atrim=end_sample={count}"]
    runner.run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(source.resolve()),
               "-af", f"aresample={RATE}," + ",".join(filters), "-ac", "1", "-ar", str(RATE),
               "-c:a", "pcm_s16le", str(output.resolve()))

def concatenate(parts: list[Path], output: Path):
    with wave.open(str(output), "wb") as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(RATE)
        for part in parts:
            with wave.open(str(part), "rb") as reader:
                if (reader.getnchannels(), reader.getsampwidth(), reader.getframerate()) != (1, 2, RATE):
                    raise MediaError("Unexpected PCM format")
                while data := reader.readframes(RATE):
                    out.writeframesraw(data)
