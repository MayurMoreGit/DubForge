import math
from ..models import Segment
from ..errors import ValidationError

def plan_segments(duration: float, size: float) -> list[Segment]:
    if not all(math.isfinite(x) and x > 0 for x in (duration, size)):
        raise ValidationError("Invalid segment dimensions")
    return [Segment(i, i * size, min((i + 1) * size, duration))
            for i in range(math.ceil(duration / size)) if i * size < duration]
