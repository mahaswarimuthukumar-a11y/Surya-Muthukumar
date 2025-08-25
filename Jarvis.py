import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import os
import pyjokes

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Male voice

# Speak function
def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio, language='en-in')
        print(f"You said: {command}")
        return command.lower()
    except:
        return ""

# Main Jarvis brain
def run_jarvis():
    command = listen()

    # Time and date
    if "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime('%d %B %Y')
        speak(f"Today is {date}")

    # Wikipedia search
    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 1)
        speak(info)

    # Play YouTube
    elif "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)

    # Google search
    elif "search" in command:
        query = command.replace("search", "")
        speak(f"Searching {query}")
        pywhatkit.search(query)

    # Open websites
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open whatsapp" in command:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    # Jokes
    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)

    # Personal info
    elif "about me" in command:
        speak("Here is what I know about you.")
        speak("Your name is Surya Muthukumar. Born on 13th May 2006 at 9:05 AM.")
        speak("You are currently studying BSc IT Second year.")
        speak("You love coding, creating projects, and building AI like me.")

    elif "about my girlfriend" in command:
        speak("Your girlfriend's name is Laxmi.")
        speak("She is the love of your life and very special to you.")
        speak("You often say that you will never leave her no matter what happens.")
        speak("You two share many beautiful memories together.")

    elif "about my family" in command:
        speak("Your family is very important to you.")
        speak("You have a close relationship with them and respect their values.")
        speak("They have always supported you in studies and personal life.")

    elif "about my friends" in command:
        speak("Your friends are like your second family.")
        speak("You value loyalty, trust, and fun moments with them.")
        speak("Even if some friends leave, you keep your best friends close.")

    # Exit
    elif "exit" in command or "quit" in command:
        speak("Goodbye Surya, have a great day!")
        exit()

    else:
        speak("I didn't understand that.")

# Intro
speak("Hello Surya. I am your personal AI assistant Jarvis. How can I help you today?")
while True:
    run_jarvis()
