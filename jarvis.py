import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import time
from google import genai
import wikipedia
import pyautogui

def close_browser():
    os.system("taskkill /F /IM msedge.exe")
    os.system("taskkill /F /IM chrome.exe")
    os.system("taskkill /F /IM brave.exe")

jarvis_awake = True

client = genai.Client(api_key="AIzaSyAQpJAh2vNRnZXcVZV3bKOrFZO7SWbbXps")

def wake_word_detected(command):
    wake_words = ["jarvis", "hey jarvis", "hello jarvis", "hey", "ok jarvis"]
    return any(word in command for word in wake_words)

def ask_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except:
        return None

def ask_ai(question):

    # ---- EMPTY COMMAND CHECK ----
    if question.strip() == "":
        return None

    # ---------- TRY GEMINI ----------
    #try:
        #response = client.models.generate_content(
            #model="gemini-2.0-flash",
            #contents="You are Jarvis assistant. Answer briefly: " + question
        #)

        #return response.text

    #except Exception as e:
        #print("Gemini Failed:", e)

    # ---------- TRY WIKIPEDIA ----------
    wiki_answer = ask_wikipedia(question)

    if wiki_answer:
        return wiki_answer

    # ---------- LOCAL FALLBACK ----------
    return local_response(question)

def local_response(question):

    if "joke" in question:
        return "Why do programmers prefer dark mode? Because light attracts bugs."

    elif "python" in question:
        return "Python is a powerful and easy to learn programming language used for AI, web development, and automation."

    elif "machine learning" in question:
        return "Machine learning is a technology that allows computers to learn from data and improve automatically."

    elif "your name" in question:
        return "I am Jarvis, your AI assistant."

    elif "help" in question:
        return "I can help you open applications, answer questions, tell jokes, and assist with daily tasks."

    else:
        return "I am still learning this topic."

# ---------------- VOICE ENGINE ----------------

def speak(text):
    import pyttsx3
    
    engine = pyttsx3.init('sapi5')

    engine.setProperty(
        'voice',
        'HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Speech\\Voices\\Tokens\\TTS_MS_EN-US_ZIRA_11.0'
    )

    engine.setProperty('rate', 170)

    print("Jarvis:", text)

    engine.say(text)
    engine.runAndWait()
    time.sleep(0.1)
    engine.stop()

# ---------------- LISTEN FUNCTION ----------------

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except:
        return ""


# ---------------- COMMAND FUNCTIONS ----------------

def tell_time():
    current_time = datetime.datetime.now().strftime("%H:%M")
    speak("The time is " + current_time)


def open_notepad():
    os.system("notepad")


def open_youtube():
    webbrowser.open("https://youtube.com")


def open_google():
    webbrowser.open("https://google.com")


# ---------------- MAIN PROGRAM ----------------

speak("Hello Ma'am, Jarvis is ready")

while True:
    command = listen()

    if command == "":
        #speak("Yes ma'am?")
        continue

    command = command.lower()

    # -------- SLEEP MODE CONTROL --------

# Go to sleep command
    if "go to sleep" in command and "jarvis" in command:
        jarvis_awake = False
        speak("Going to sleep. Say wake up Jarvis to activate me.")
        continue

# Wake up command (works even when sleeping)
    if "wake up " in command:
        jarvis_awake = True
        speak("I am awake and ready.")
        continue

# If sleeping → ignore EVERYTHING else
    if not jarvis_awake:
        continue

    # -------------------------------------------------

    # Wake word check
    if not wake_word_detected(command):
        continue

    # Remove wake words from command
    for word in ["hey jarvis", "hello jarvis", "ok jarvis", "jarvis", "hey"]:
        command = command.replace(word, "")

    command = command.strip()

    command = command.replace("minimise", "minimize")
    command = command.replace("maximise", "maximize")

    print("COMMAND:", command)
    
    #------BASIC COMMANDS-------

    if "hello" in command:
        speak("Hello, how can I help you?")

    elif "time" in command:
        tell_time()

    #elif "open notepad" in command:
     #   speak("Opening Notepad")
     #   open_notepad()

    elif command.startswith("open "):
        site = command.replace("open ", "").strip()
        speak(f"Opening {site}")
        webbrowser.open(f"https://www.{site}.com")
        continue
        
    elif "open youtube" in command:
        speak("Opening YouTube")
        open_youtube()
        continue

    elif "open google" in command:
        speak("Opening Google")
        open_google()
        continue

    #elif "close notepad" in command:
       # speak("Closing Notepad")
        #os.system("taskkill /f /im notepad.exe")

    #elif "close chrome" in command:
        #speak("Closing Chrome")
        #os.system("taskkill /f /im chrome.exe")
    
    #elif "take screenshot" in command:
        #speak("Taking screenshot and saved")
        #import pyautogui
        #pyautogui.screenshot("screenshot.png")

        # -------- SYSTEM CONTROL COMMANDS --------

    elif "shutdown system" in command or "shutdown pc" in command:
        speak("Shutting down system")
        os.system("shutdown /s /t 5")
        continue
    elif "restart system" in command or "restart computer" in command:
        speak("Restarting system")
        os.system("shutdown /r /t 5")
        continue

    elif "sleep system" in command:
        speak("Putting system to sleep")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        continue

    elif "lock system" in command:
        speak("Locking the system")
        os.system("rundll32.exe user32.dll,LockWorkStation")
        continue

    # -------- APPLICATION COMMANDS --------

    elif "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc")
        continue

    elif "open command prompt" in command or "open cmd" in command:
        speak("Opening Command Prompt")
        os.system("start cmd")
        continue

    elif "open file explorer" in command or "open file" in command:
        speak("Opening File Explorer")
        os.system("explorer")
        continue

    elif "open paint" in command:
        speak("Opening Paint")
        os.system("mspaint")
        continue

    elif "open ms word" in command:
        speak("Opening Microsoft Word")
        os.system("start winword")
        continue

    elif "open excel" in command:
        speak("Opening Microsoft Excel")
        os.system("start excel")
        continue

    elif "open powerpoint" in command:
        speak("Opening PowerPoint")
        os.system("start powerpnt")
        continue

    # -------- MEDIA / SOUND COMMANDS --------

    elif "volume up" in command:
        pyautogui.press("volumeup")
        continue

    elif "volume down" in command:
        pyautogui.press("volumedown")
        continue

    elif "mute volume" in command:
        pyautogui.press("volumemute")
        continue

    # -------- WINDOW CONTROL --------

    elif "minimize window" in command or "minimise window" in command:
        pyautogui.hotkey("win", "down")
        continue

    elif "maximize window" in command:
        pyautogui.hotkey("win", "up")
        continue

    elif "switch window" in command or "change window" in command:
        pyautogui.hotkey("alt", "tab")
        continue

    # -------- INTERNET QUICK COMMANDS --------

    elif "search google for" in command:
        search = command.replace("search google for", "")
        speak("Searching Google")
        webbrowser.open(f"https://www.google.com/search?q={search}")
        continue

    elif "search youtube for" in command:
        search = command.replace("search youtube for", "")
        speak("Searching YouTube")
        webbrowser.open(f"https://www.youtube.com/results?search_query={search}")
        continue

    # -------- TIME / DATE --------

    elif "date today" in command or "what is today's date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak("Today's date is " + today)

    # -------- SCREENSHOT WITH TIME --------

    elif "take screenshot with time" in command or "take screenshot" in command:
        filename = f"screenshot_{int(time.time())}.png"
        pyautogui.screenshot(filename)
        speak("Screenshot saved")
        continue

    #elif "open youtube" in command:
        #speak("Opening YouTube")
        #webbrowser.open("https://www.youtube.com")

    #elif "open google" in command:
        #speak("Opening Google")
        #webbrowser.open("https://www.google.com")
        # -------- CLOSE APPLICATION COMMANDS --------

    elif "close chrome" in command:
        speak("Closing Chrome")
        os.system("taskkill /f /im chrome.exe")

    elif "close calculator" in command:
        speak("Closing Calculator")
        os.system("taskkill /f /im calculator.exe")
        continue

    elif "close command prompt" in command or "close cmd" in command:
        speak("Closing Command Prompt")
        os.system("taskkill /f /im cmd.exe")
        continue

    elif "close file explorer" in command or "close file" in command:
        speak("Closing File Explorer")
        os.system("taskkill /f /im explorer.exe")
        continue

    elif "close paint" in command:
        speak("Closing Paint")
        os.system("taskkill /f /im mspaint.exe")
        continue

    elif "close ms word" in command:
        speak("Closing Microsoft Word")
        os.system("taskkill /f /im winword.exe")
        continue

    elif "close excel" in command:
        speak("Closing Microsoft Excel")
        os.system("taskkill /f /im excel.exe")
        continue

    elif "close powerpoint" in command:
        speak("Closing PowerPoint")
        os.system("taskkill /f /im powerpnt.exe")
        continue

    elif "close youtube" in command:
        speak("Closing YouTube")
        os.system("taskkill /f /im msedge.exe")
        continue

    elif "close google" in command:
        speak("Closing Google")
        os.system("taskkill /f /im msedge.exe")
        continue

    elif "close window" in command or "close current window" in command:
        speak("Closing current window")
        pyautogui.hotkey("alt", "f4")
        continue

    elif "stop" in command or "exit" in command:
        speak("See you, good day ma'am")
        break

    else:
        ai_reply = ask_ai(command)

        if ai_reply:
            speak(ai_reply)
        else:
            speak("I am still learning this topic.")

        # AIzaSyAQpJAh2vNRnZXcVZV3bKOrFZO7SWbbXps