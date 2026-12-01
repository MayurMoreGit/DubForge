import pytest
from dubforge.media.audio import tempo_filters
from dubforge.errors import MediaError

@pytest.mark.parametrize("ratio", [0.25,0.5,1,1.5,2,4,9])
def test_tempo_chain(ratio):
    import math
    values = [float(f.split("=")[1]) for f in tempo_filters(ratio)]
    assert all(0.5<=v<=2 for v in values)
    assert math.prod(values)==pytest.approx(ratio)

def test_invalid_tempo():
    with pytest.raises(MediaError): tempo_filters(0)
