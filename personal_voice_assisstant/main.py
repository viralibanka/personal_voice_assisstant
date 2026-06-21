from speech_input import listen
from speech_output import speak
from command_handler import execute_command

speak("Hello, I am your voice assistant.")

while True:

    command = listen()

    if command in [
        "could not understand",
        "service error",
        "error"
    ]:
        speak(command)
        continue

    response = execute_command(command)

    if response == "exit":
        speak("Goodbye")
        break

    speak(response)