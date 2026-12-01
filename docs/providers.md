# Provider adapters

The `Transcriber`, `Translator` and `Synthesizer` protocols in `providers/base.py` receive text/language tags and local paths. The synthesizer must write an FFmpeg-readable audio file at the requested path. Empty ASR strings denote no understood speech. Nonempty ASR with empty translation is a failure. Raise `ProviderError` for operational failures. The synchronous pipeline expects synchronous adapter methods; the Google translation adapter bridges its async client using `asyncio.run`, so call it from a synchronous context.

Google ASR uses language tags such as en-US; Google translation maps source to its primary subtag, and gTTS maps target to primary subtag. Supported tags depend on the service. The package validates syntax, not vendor language support. Use `examples/custom_provider.py` to inject an alternative adapter. Local model support is a future contribution, not an implemented feature.

Upstream references: https://pypi.org/project/googletrans/4.0.2/ ; https://pypi.org/project/SpeechRecognition/ ; https://gtts.readthedocs.io/en/stable/module.html .
