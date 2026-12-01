from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class MediaInfo:
    duration: float
    has_audio: bool
    has_video: bool

@dataclass(frozen=True)
class Segment:
    index: int
    start: float
    end: float

    @property
    def duration(self) -> float:
        return self.end - self.start

@dataclass(frozen=True)
class Caption:
    segment: Segment
    source: str
    translated: str

@dataclass(frozen=True)
class DubResult:
    output: Path
    duration: float
    captions: tuple[Caption, ...]
    job_id: str | None = None
