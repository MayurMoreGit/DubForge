"""Deterministic test doubles. Not speech recognition or actual speech synthesis."""
from pathlib import Path
import math
import struct
import wave
from .base import Providers

class DemoSpeech:
    def transcribe(self, audio: Path, language: str) -> str:
        return "Hello world"

class DemoTranslation:
    def translate(self, text: str, source: str, target: str) -> str:
        return {"hi": "नमस्ते दुनिया", "es": "Hola mundo", "fr": "Bonjour le monde"}.get(target, text)

class DemoTone:
    def synthesize(self, text: str, language: str, output: Path) -> None:
        rate = 16000
        with wave.open(str(output), "wb") as wav:
            wav.setnchannels(1); wav.setsampwidth(2); wav.setframerate(rate)
            wav.writeframes(b"".join(struct.pack("<h", int(1800 * math.sin(2 * math.pi * 440 * n / rate))) for n in range(rate // 2)))

def demo_providers() -> Providers:
    return Providers(DemoSpeech(), DemoTranslation(), DemoTone())
