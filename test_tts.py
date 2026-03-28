from utils.translate import translate_to_all_languages
from utils.tts import generate_audio

text = "Welcome to our AI-powered voice translator!"

# Step 1: Translate
translations = translate_to_all_languages(text)

# Step 2: Generate speech
audio_files = generate_audio(translations)

# Output paths
for lang, path in audio_files.items():
    print(f"{lang} audio saved at: {path}")
