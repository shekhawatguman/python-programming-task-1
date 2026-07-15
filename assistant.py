from speech_engine import listen, speak
import datetime
import webbrowser


def process(command):

    if "hello" in command:

        speak("Hello! How can I help you?")

    elif "time" in command:

        current = datetime.datetime.now().strftime("%I:%M %p")

        speak(f"The time is {current}")

    elif "date" in command:

        today = datetime.datetime.now().strftime("%d %B %Y")

        speak(f"Today's date is {today}")

    elif "search" in command:

        topic = command.replace("search", "")

        speak("Searching")

        webbrowser.open(
            f"https://www.google.com/search?q={topic}"
        )

    elif "exit" in command:

        speak("Goodbye")

        exit()

    else:

        speak("I didn't understand.")


speak("Voice assistant started")

while True:

    cmd = listen()

    if cmd:

        process(cmd)