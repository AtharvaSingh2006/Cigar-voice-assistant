import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os

from ai import ask_ai

# --------------------
# Text to Speech
# --------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# --------------------
# Speech to Text
# --------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""

# --------------------
# Command Handler
# --------------------
def handle_command(cmd):
    if "hello" in cmd:
        speak("Hello, I am your AI voice assistant")

    elif "time" in cmd:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")

    elif "open chrome" in cmd:
        speak("Opening Chrome")
        os.startfile("chrome.exe")

    elif "open google" in cmd:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "exit" in cmd or "stop" in cmd:
        speak("Goodbye")
        exit()

    else:
        speak("Thinking")
        answer = ask_ai(cmd)
        speak(answer)

# --------------------
# Main Loop
# --------------------
speak("Voice assistant started")

while True:
    command = listen()
    if command:
        handle_command(command)
