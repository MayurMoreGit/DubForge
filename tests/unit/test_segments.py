import pytest
from dubforge.services.segments import plan_segments
from dubforge.errors import ValidationError

@pytest.mark.parametrize("duration,size,count", [(10,3,4),(10,5,2),(0.2,1,1),(2.4,1,3)])
def test_contiguous(duration,size,count):
    parts = plan_segments(duration,size)
    assert len(parts)==count
    assert parts[0].start==0 and parts[-1].end==duration
    assert all(a.end==b.start for a,b in zip(parts,parts[1:]))
    assert sum(p.duration for p in parts)==pytest.approx(duration)

def test_invalid():
    with pytest.raises(ValidationError): plan_segments(0,1)
