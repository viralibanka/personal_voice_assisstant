import webbrowser
import datetime
import os

def execute_command(command):

    if "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif "search" in command:
        query = command.replace("search", "")
        webbrowser.open(
            f"https://www.google.com/search?q={query}"
        )
        return f"Searching for {query}"

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The time is {current_time}"

    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        return f"Today's date is {current_date}"

    elif "open notepad" in command:
        os.system("notepad")
        return "Opening Notepad"
    elif any(word in command for word in ["exit", "quit", "stop", "goodbye"]):
        return "exit"

    return "Command not recognized"