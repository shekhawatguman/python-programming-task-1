# reminder.py

import threading
import time
from speech_engine import speak


def set_reminder(seconds, message):
    """
    Set a reminder after a specified number of seconds.

    Args:
        seconds (int): Time to wait before reminding.
        message (str): Reminder message.
    """

    def reminder_task():
        time.sleep(seconds)

        print("\n==========================")
        print("REMINDER:", message)
        print("==========================\n")

        # Audible alert
        for _ in range(3):
            speak(message)

    thread = threading.Thread(target=reminder_task)
    thread.daemon = True
    thread.start()

    print(f"Reminder set for {seconds} seconds.")


# --------------------------
# Test the module
# --------------------------

if __name__ == "__main__":
    seconds = int(input("Enter reminder time (seconds): "))
    message = input("Enter reminder message: ")

    set_reminder(seconds, message)

    print("Waiting for reminder...")

    # Keep program running
    while True:
        time.sleep(1)