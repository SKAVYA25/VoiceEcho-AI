from gtts import gTTS
import os

def generate_audio(translations, output_dir="audio"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    audio_paths = {}

    for lang, text in translations.items():
        try:
            tts = gTTS(text=text, lang=get_language_code(lang))
            file_path = f"{output_dir}/{lang.lower()}.mp3"
            tts.save(file_path)
            audio_paths[lang] = file_path
        except Exception as e:
            print(f"❗ Error generating audio for {lang}: {e}")

    return audio_paths

# Map readable name to gTTS-supported language codes
def get_language_code(lang_name):
    codes = {
        "Hindi": "hi",
        "Tamil": "ta",
        "Malayalam": "ml",
        "French": "fr",
        "Spanish": "es",
        "Japanese": "ja",
        "German": "de"
    }
    return codes.get(lang_name, "en")
