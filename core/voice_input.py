import speech_recognition as sr

def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language="en-in")
            print(f"You said: {query}")
            return query.lower()
        except sr.WaitTimeoutError:
            print("Jarvis: No speech detected.")
            return ""
        except sr.UnknownValueError:
            print("Jarvis: Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            print("Jarvis: Speech service error.")
            return ""
