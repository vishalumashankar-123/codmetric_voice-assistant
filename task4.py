# Simple Voice Assistant
import speech_recognition as sr
import pyttsx3
import datetime
import random

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source)

        try:
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio)
            print("You:", command)
            return command.lower()

        except sr.UnknownValueError:
            return "sorry"
        except sr.RequestError:
            return "error"

def process_command(command):
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the computer go to the doctor? Because it had a virus!",
        "Why was the computer cold? It left its Windows open!"
    ]

    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")

    elif "how are you" in command:
        speak("I am doing well. Thank you for asking.")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    elif "joke" in command:
        speak(random.choice(jokes))

    elif "bye" in command or "goodbye" in command:
        speak("Goodbye! Have a nice day.")
        return False

    elif command == "sorry":
        speak("Sorry, I could not understand what you said.")

    elif command == "error":
        speak("Speech recognition service is unavailable.")

    else:
        speak("I don't know that command yet.")

    return True

# Main Program
speak("Voice Assistant Started")

running = True

while running:
    command = listen()
    running = process_command(command)

print("Assistant Stopped")