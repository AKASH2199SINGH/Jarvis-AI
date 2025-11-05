from core.system_control import open_app, close_app, add_app

def process_command(command: str):
    command = command.lower().strip()

    if command.startswith("open "):
        app = command.replace("open ", "", 1)
        open_app(app)

    elif command.startswith("close "):
        app = command.replace("close ", "", 1)
        close_app(app)

    elif command.startswith("add app "):
        # Example: add app vlc C:\Program Files\VideoLAN\VLC\vlc.exe
        parts = command.split(" ", 3)
        if len(parts) == 4:
            _, _, app, path = parts
            add_app(app, path)
        else:
            print("Jarvis: Usage -> add app <name> <path>")

    else:
        print("Jarvis: Sorry, I don't know how to do that yet.")
