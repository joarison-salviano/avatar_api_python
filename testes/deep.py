from deep_translator import GoogleTranslator

def traduzir(texto):
    return GoogleTranslator(
        source="auto",
        target="pt"
    ).translate(texto)