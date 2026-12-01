from pathlib import Path
from ..errors import ProviderError

class GoogleTTS:
    def synthesize(self, text: str, language: str, output: Path) -> None:
        try:
            from gtts import gTTS
            gTTS(text=text, lang=language.split("-")[0].lower(), timeout=30).save(str(output))
        except ImportError as exc:
            raise ProviderError("Install dubforge-toolkit[online]") from exc
        except Exception as exc:
            raise ProviderError("Speech synthesis failed") from exc
