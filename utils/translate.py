from googletrans import Translator

translator = Translator()

LANGUAGE_CODES = {
    "Hindi": "hi",
    "Tamil": "ta",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "Japanese": "ja",
    "German": "de"
}

def translate_to_all_languages(text):
    translations = {}
    for lang, code in LANGUAGE_CODES.items():
        try:
            translated = translator.translate(text, dest=code)
            translations[lang] = translated.text
        except Exception as e:
            print(f"⚠️ Error translating to {lang}: {e}")
            translations[lang] = "[Translation failed]"
    return translations
