"""Replace only the translation provider; use demo ASR/TTS for a safe offline example."""
from dubforge.providers.base import Providers
from dubforge.providers.demo import demo_providers
from dubforge.harness.runner import evaluate
from dubforge.evals.dataset import load_cases

class DictionaryTranslator:
    def translate(self, text, source, target):
        return {"hi":"नमस्ते दुनिया","fr":"Bonjour le monde","es":"Hola mundo"}[target]

if __name__ == "__main__":
    base=demo_providers()
    print(evaluate(load_cases(),Providers(base.transcriber,DictionaryTranslator(),base.synthesizer)))
