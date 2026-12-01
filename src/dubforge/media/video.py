from pathlib import Path
from .runner import CommandRunner

def mux_video(source: Path, audio: Path, output: Path, duration: float, runner: CommandRunner):
    # Explicit duration and padded audio: never shorten the video to the speech length.
    runner.run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(source.resolve()),
               "-i", str(audio.resolve()), "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "-1",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
               "-c:a", "aac", "-af", "apad", "-t", str(duration), "-movflags", "+faststart", str(output.resolve()))
