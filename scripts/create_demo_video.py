"""Generate a copyright-free synthetic video for local smoke tests."""
import argparse
from pathlib import Path
from dubforge.media.runner import CommandRunner

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("output",type=Path); args=p.parse_args()
    CommandRunner().run("ffmpeg","-v","error","-n","-f","lavfi","-i","color=c=navy:s=320x240:r=25:d=4","-f","lavfi","-i","sine=frequency=220:duration=4","-c:v","libx264","-c:a","aac",str(args.output.resolve()))
