# Architecture and trade-offs

`cli.py` handles argument parsing, consent and optional sidecars. `config.py` validates input and settings. `services/pipeline.py` coordinates a synchronous sequential pipeline. Each stage receives a bounded segment; ASR/translation/TTS implement protocols under `providers/`. `media/` uses FFmpeg via argument vectors without shell interpolation. `storage/jobs.py` keeps optional SQLite state, not transcripts.

Fixed chunk boundaries are rounded to absolute PCM frame indexes to avoid sample drift. Short speech receives trailing silence; long speech is time-compressed with chained atempo filters. Exact linguistic timing is not guaranteed. A complete temporary MP4 is written before publication, using hard links for no-overwrite (requires filesystem support) or atomic replacement for explicit overwrite. Sidecar SRT and DB updates are separate operations, not an atomic transaction with the video. Interrupted jobs may remain marked running. Temporary files live in the output directory and are removed on normal exceptions; forced termination can leave artifacts.

No web server or remote DB is included because this is currently a local CLI. SQLite supports history without infrastructure. A future worker system can reuse the pipeline and provider interfaces.
