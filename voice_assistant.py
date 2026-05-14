import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize engine
engine = pyttsx3.init()

# Voice settings
voices = engine.getProperty('voices')

# Select female voice (change 0 or 1 if needed)
engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)


# Speak Function
def speak(text):
    print("Assistant:", text)

    engine.say(text)
    engine.runAndWait()


# Take Voice Command
def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5)

            print("Recognizing...")
            command = recognizer.recognize_google(audio)

            print("You said:", command)

            return command.lower()

        except sr.UnknownValueError:
            speak("Sorry, I did not understand.")
            return ""

        except sr.WaitTimeoutError:
            speak("No voice detected.")
            return ""

        except Exception as e:
            print("Error:", e)
            speak("Error occurred.")
            return ""


# Main Program
def run_assistant():

    speak("Hello. I am your voice assistant.")

    while True:

        command = take_command()

        # HELLO
        if "hello" in command:
            speak("Hello, how can I help you?")

        # TIME
        elif "time" in command:

            current_time = datetime.datetime.now().strftime("%I:%M %p")

            speak(f"The current time is {current_time}")

        # DATE
        elif "date" in command:

            current_date = datetime.datetime.now().strftime("%d %B %Y")

            speak(f"Today's date is {current_date}")

        # SEARCH
        elif "search" in command:

            speak("What do you want to search?")

            search = take_command()

            if search != "":
                url = f"https://www.google.com/search?q={search}"

                webbrowser.open(url)

                speak(f"Searching {search}")

        # OPEN YOUTUBE
        elif "youtube" in command:
            webbrowser.open("https://www.youtube.com")

            speak("Opening YouTube")

        # EXIT
        elif "exit" in command or "stop" in command:
            speak("Goodbye")
            break

        elif command != "":
            speak("Command not found")


# Run Assistant
run_assistant()
