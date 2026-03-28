import speech_recognition as sr

def record_and_transcribe():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening... Speak something in English.")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print("📝 Recognized:", text)
        return text
    except sr.UnknownValueError:
        print("❗ Could not understand audio.")
        return None
    except sr.RequestError as e:
        print(f"❌ Could not request results; {e}")
        return None
