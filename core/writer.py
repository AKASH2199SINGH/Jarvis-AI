import pyautogui
import time
import subprocess
from core.voice_output import speak
from core.llm_integration import ask_llm

def write_in_notepad(query):
    speak("Generating content with Gemini...")
    content = ask_llm(query)
    speak("Opening Notepad to write.")
    
    subprocess.Popen("notepad.exe")
    time.sleep(2)  # wait for Notepad to open
    pyautogui.typewrite(content, interval=0.01)

def write_in_vscode(query, filename="generated_code.py"):
    speak("Generating code with Gemini...")
    code = ask_llm(query)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(code)

    speak("Opening VS Code to show the code.")
    subprocess.Popen(["code", filename])  # VS Code must be in PATH
