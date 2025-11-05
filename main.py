from core.voice_input import listen_command
from core.voice_output import speak
from core.brain import process_command

def main():
    speak("Hello, I am your ellaa powered by Gemini. How can I help you?")
    while True:
        query = listen_command()
        if query:
            if "exit" in query or "quit" in query:
                speak("Goodbye! Have a great day.")
                break
            process_command(query)

if __name__ == "__main__":
    main()
