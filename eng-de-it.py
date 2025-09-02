import speech_recognition as sr
import pyttsx3
import requests
import time

recognizer = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def set_voice_by_language(lang_code):
    voices = engine.getProperty('voices')
    lang_code = lang_code.lower()
    for voice in voices:
        languages = []
        try:
            for lang in voice.languages:
                if isinstance(lang, bytes):
                    languages.append(lang.decode('utf-8').lower())
                else:
                    languages.append(str(lang).lower())
        except Exception:
            pass  # suppress errors silently
        try:
            if lang_code in voice.id.lower() or any(lang_code in lang for lang in languages):
                engine.setProperty('voice', voice.id)
                return True
        except Exception:
            pass
    return False

def translate(text, to_lang):
    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": text, "langpair": f"en|{to_lang}"},
            timeout=5
        )
        result = response.json()
        return result['responseData']['translatedText']
    except Exception:
        return None  # silently ignore translation errors

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception:
        pass

def listen_after_enter():
    try:
        input("\n🎤 Press [Enter] to start recording...")

        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            print("🎙️ Recording... speak now. Press Ctrl+C to stop.", flush=True)

            try:
                audio = recognizer.listen(source, timeout=None)
                return audio
            except KeyboardInterrupt:
                print("\n⛔ Recording interrupted.")
                return None
            except Exception:
                return None
    except Exception:
        return None

def main():
    try:
        set_voice_by_language('en-gb')
    except Exception:
        pass

    print("👋 Language Assistant is ready!", flush=True)
    print("🗣 Press Enter to start talking. Use Ctrl+C to stop recording.", flush=True)
    print("Say 'goodbye' to exit.\n", flush=True)

    while True:
        audio = listen_after_enter()
        if not audio:
            continue

        try:
            text = recognizer.recognize_google(audio)
            print("📝 You said:", text, flush=True)
        except (sr.UnknownValueError, sr.RequestError):
            continue

        if "goodbye" in text.lower():
            try:
                speak("Goodbye! Keep practicing.")
            except Exception:
                pass
            break

        german = translate(text, "de")
        if german:
            try:
                if set_voice_by_language('de'):
                    speak("In German, that is: " + german)
                else:
                    speak("In German, that is: " + german)
            except Exception:
                pass
            print("🇩🇪 German:", german, flush=True)
            time.sleep(1)

        italian = translate(text, "it")
        if italian:
            try:
                if set_voice_by_language('it'):
                    speak("In Italian, that is: " + italian)
                else:
                    speak("In Italian, that is: " + italian)
            except Exception:
                pass
            print("🇮🇹 Italian:", italian, flush=True)

if __name__ == "__main__":
    main()
