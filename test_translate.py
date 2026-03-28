from utils.translate import translate_to_all_languages

english_text = "Hello, how are you?"

translations = translate_to_all_languages(english_text)

for lang, translated_text in translations.items():
    print(f"{lang}: {translated_text}")
