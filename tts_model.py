from gtts import gTTS
import os

def speak(text, lang="en"):
    os.makedirs("static", exist_ok=True)

    file_path = f"static/output_{lang}.mp3"
    tts = gTTS(text=text, lang=lang)
    tts.save(file_path)

    return file_path