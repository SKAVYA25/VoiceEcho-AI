import streamlit as st
from utils.recorder import record_and_transcribe
from utils.translate import translate_to_all_languages
from utils.tts import generate_audio

st.set_page_config(page_title="Voice Echo AI", layout="centered")

st.title("🌍 VoiceEcho AI")
st.subheader("🎙️ Speak in English → 🧠 Translate → 🔊 Hear it in multiple languages")

# Step 1: Record and transcribe voice input
if st.button("🎤 Record Your Voice"):
    with st.spinner("Listening..."):
        text = record_and_transcribe()
    
    if text:
        st.success(f"📝 Detected: {text}")

        # Step 2: Translate to all languages
        translations = translate_to_all_languages(text)

        # Step 3: Generate audio
        audio_files = generate_audio(translations)

        # Step 4: Display language, text, and audio
        st.subheader("🔊 Hear Your Translations in Multiple Languages")
        for lang in translations:
            st.markdown(f"### 🌐 {lang}")
            st.markdown(f"**Translated Text:** {translations[lang]}")
            st.audio(audio_files[lang], format="audio/mp3", start_time=0)
            st.markdown("---")
    else:
        st.error("❗ Could not understand your voice. Try again.")
