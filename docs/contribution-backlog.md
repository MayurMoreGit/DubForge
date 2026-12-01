# Proposed GitHub issues

These are real limitations or enhancements, not existing published issues. The maintainer should review and create them separately.

| ID | Title | Difficulty / labels | Acceptance criteria |
|---|---|---|---|
| 1 | Add Windows CI | Easy / ci, good first issue | Run unit and media tests on Windows; document FFmpeg setup. |
| 2 | Validate provider language support | Easy / providers | Reject unsupported target before first request; test dialect handling with mocks. |
| 3 | Add silence-aware segment boundaries | Medium / media | Preserve total time, avoid cutting speech at detected pauses, add synthetic speech/silence tests. |
| 4 | Add local Whisper ASR adapter | Medium / asr | Optional dependency, CPU mode, no model download in CI, mocked model test. |
| 5 | Add bounded network retries | Medium / reliability | Retry transient failures only, exponential backoff, deterministic mocked tests. |
| 6 | Add background audio mixing | Medium / media | Optional mix volume with documented original-voice leakage; verify sample duration and audio stream. |
| 7 | Add multilingual human-reviewed eval corpus | Medium / evals | Licensed examples, multiple acceptable references, dataset schema and regression report. |
| 8 | Add interrupted-job reconciliation | Medium / database | Explicit stale-job recovery policy; test restart and concurrent access. |
| 9 | Add duration drift and intelligibility evaluation | Advanced / evals | Measure actual audio timing and intelligibility against licensed speech; report methodology. |
| 10 | Add bounded parallel segment execution | Advanced / performance | Keep order, cap concurrency, cancel on failure, benchmark and verify cleanup. |
| 11 | Make sidecar publication failure recoverable | Medium / reliability | Clear status and safe retry without overwriting successful video. |
| 12 | Handle unsupported hard-link filesystems | Medium / portability | Document and test safe no-overwrite strategy without risking existing output. |
| 13 | Extend provider adapter contract tests | Easy / testing | Add missing dependency, malformed response and retry/rate-limit fixtures beyond existing mocked success and failure tests. |
| 14 | Add speech-rate safety limit | Medium / audio | Configurable rate ceiling and explicit policy when speech cannot fit; tests at boundaries. |
