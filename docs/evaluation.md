# Evaluation and harness

`dubforge eval` runs three deterministic translation smoke cases bundled with the package. Results include exact-match rate, per-case latency and error type. Exact match normalizes Unicode, case, punctuation and whitespace; it penalizes valid alternative translations. WER uses token edit distance for ASR and can exceed 1. Empty-reference WER uses denominator 1 by convention. No semantic or TTS naturalness score is claimed.

Custom dataset JSON is a nonempty array with unique IDs:

```json
[{"id":"asr-001","kind":"asr","source":"en-US","audio":"sample.wav","expected":"hello world"},
 {"id":"tr-001","kind":"translation","source":"en","target":"hi","text":"Hello world","expected":"नमस्ते दुनिया"}]
```

Audio paths are relative to the dataset. Use licensed or self-recorded fixtures. `--min-score` controls the exact-match gate; any provider error fails the command. Live latency is observational, not a stable regression threshold. For real translation use multiple references or semantic/human assessment; for TTS add intelligibility and duration tests. Offline FFmpeg integration tests exercise media behavior independent of language quality.
