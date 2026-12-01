# Baseline verification

Local run: Linux, Python 3.13.5, FFmpeg and FFprobe available.

- `python -m pytest --cov=dubforge --cov-report=term-missing -q`: 39 passed, 92% statement coverage (521 statements, 40 missed).
- `PYTHONPATH=src python -m dubforge eval`: 3/3 deterministic translation smoke fixtures passed, zero harness errors.
- `python -m pip wheel --no-deps --no-build-isolation .`: wheel build succeeded.
- Media tests use generated input video and exercise real FFmpeg processing, exact PCM sample counts, duration preservation, silence, failure cleanup and CLI sidecars.
- Google provider contracts were exercised with mocked vendor modules, not live services. Real transcription, translation, TTS quality, other Python versions and Windows have not been verified here. GitHub Actions is configured, not run on GitHub.

These results describe the supplied baseline, not a performance or model-quality benchmark. Re-run tests after modifications.
