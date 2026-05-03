import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import pyautogui
import time
import pywhatkit
from datetime import datetime

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        try:
            # noinspection PyUnresolvedReferences
            text = r.recognize_google(audio)
            print("You (voice):", text)
            return text.lower()
        except sr.UnknownValueError:
            pass

    except sr.WaitTimeoutError:
        pass

    # 🔥 TYPE OPTION (ONE TIME)
    typed = input("Type command (or press Enter to skip): ").strip()

    if typed:
        print("You (typed):", typed)
        return typed.lower()

    return ""  # 🔥 empty → main loop will call listen again


def open_chrome(url):
    result = os.system(f"start chrome {url}")
    if result != 0:
        webbrowser.open(url)


def respond(cmd):
    if not cmd:
        return
    # 🔥 INSTAGRAM SEARCH
    elif "instagram" in cmd and "search" in cmd:
        query = cmd.replace("search", "").replace("instagram", "").replace("on instagram", "").strip()
        if query:
            speak("Searching " + query + " on Instagram")
            open_chrome(f"https://www.instagram.com/explore/tags/{query}/")

    # 🔥 WHATSAPP SEARCH (OPEN CHAT VIA WEB)
    elif "whatsapp" in cmd and "search" in cmd:
        query = cmd.replace("search", "").replace("whatsapp", "").strip()
        if query:
            speak("Opening WhatsApp chat for " + query)
            open_chrome("https://web.whatsapp.com")

    # 🔥 GOOGLE + PLAY
    if "play" in cmd and "search" in cmd:
        song = cmd.replace("search", "").replace("play", "").replace("song", "").strip()
        if song:
            speak("Playing " + song)
            pywhatkit.playonyt(song)

    elif "chrome" in cmd:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "google" in cmd and "search" not in cmd:
        speak("Opening Google")
        open_chrome("https://www.google.com")

    elif "search" in cmd:
        query = cmd.replace("search", "").strip()
        if query:
            speak("Searching " + query)
            open_chrome(f"https://www.google.com/search?q={query}")

    elif "play" in cmd:
        song = cmd.replace("play", "").replace("song", "").strip()
        if song:
            speak("Playing " + song)
            pywhatkit.playonyt(song)

    elif "open" in cmd:
        app = cmd.replace("open", "").strip()

        if "notepad" in app:
            os.system("notepad")

        elif "calculator" in app:
            os.system("calc")

        elif "youtube" in app:
            open_chrome("https://www.youtube.com")

        elif "instagram" in app:
            open_chrome("https://www.instagram.com")

        elif "whatsapp" in app:
            open_chrome("https://web.whatsapp.com")

        else:
            os.system(f"start {app}")

    elif "shutdown" in cmd:
        speak("Shutting down")
        os.system("shutdown /s /t 10")

    elif "restart" in cmd:
        speak("Restarting")
        os.system("shutdown /r /t 5")

    elif "screenshot" in cmd:
        speak("Taking screenshot")
        time.sleep(2)
        pyautogui.screenshot().save("ss.png")

    elif "time" in cmd:
        speak(datetime.now().strftime("%H:%M"))

    elif "exit" in cmd:
        speak("Goodbye")
        exit()

    else:
        speak("Command not recognized")


# MAIN LOOP (AUTO LOOP 🔁)
speak("Assistant started")

while True:
    command = listen()
    print("DEBUG:", command)

    if command:
        respond(command)

    # 🔥 ALWAYS GO BACK TO LISTENING AUTOMATICALLY
