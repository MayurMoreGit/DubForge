import pytest
from dubforge.config import DubConfig, validate_paths
from dubforge.errors import ValidationError

@pytest.mark.parametrize("kwargs", [{"segment_seconds":0},{"segment_seconds":float("nan")},{"source_lang":"?"},{"media_timeout":0},{"target_lang":""}])
def test_invalid_config(kwargs):
    with pytest.raises(ValidationError):
        DubConfig(**kwargs).validate()

def test_paths(tmp_path):
    source = tmp_path / "input.mp4"
    source.touch()
    with pytest.raises(ValidationError):
        validate_paths(source, source, True)
    out = tmp_path / "out.mp4"
    out.touch()
    with pytest.raises(ValidationError):
        validate_paths(source, out)
    validate_paths(source, out, True)
