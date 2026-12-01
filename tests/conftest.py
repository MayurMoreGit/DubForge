import shutil
import pytest
from dubforge.media.runner import CommandRunner

@pytest.fixture
def sample_video(tmp_path):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        pytest.skip("FFmpeg unavailable")
    path = tmp_path / "input.mp4"
    CommandRunner().run("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=blue:s=160x120:r=25:d=2.4", "-f", "lavfi", "-i", "sine=frequency=220:duration=2.4", "-c:v", "libx264", "-c:a", "aac", str(path))
    return path
