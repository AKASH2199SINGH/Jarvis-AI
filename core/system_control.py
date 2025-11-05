import json
import os
import subprocess
import psutil

APPS_FILE = "apps.json"

# Load apps.json
def load_apps():
    if not os.path.exists(APPS_FILE):
        with open(APPS_FILE, "w") as f:
            json.dump({}, f)
    with open(APPS_FILE, "r") as f:
        return json.load(f)

def save_apps(apps):
    with open(APPS_FILE, "w") as f:
        json.dump(apps, f, indent=4)

# Global dictionary
APPS = load_apps()

def open_app(app_name):
    try:
        key = app_name.lower().strip()
        if key in APPS:
            path = APPS[key]
            
            # Check if app requires admin (common examples)
            admin_apps = ["powershell", "cmd", "task manager"]
            if key in admin_apps:
                confirm = input(f"Jarvis: {app_name} requires Admin permission. Do you want to continue? (yes/no): ").strip().lower()
                if confirm != "yes":
                    print(f"Jarvis: Aborting {app_name}")
                    return
                # Run as Admin
                subprocess.run(f'start "" "{path}"', shell=True)
            else:
                subprocess.Popen(path if isinstance(path, list) else [path])
            print(f"Jarvis: Opening {app_name}")
        else:
            print(f"Jarvis: I don't know this app ({app_name}). Please add it.")
    except Exception as e:
        print(f"Jarvis: Error opening {app_name} -> {e}")

def close_app(app_name):
    try:
        key = app_name.lower().strip()
        if key in APPS:
            exe_name = os.path.basename(APPS[key])
            found = False
            for proc in psutil.process_iter(['name']):
                if exe_name.lower() in proc.info['name'].lower():
                    proc.kill()
                    found = True
                    print(f"Jarvis: Closed {app_name}")
            if not found:
                print(f"Jarvis: {app_name} was not running.")
        else:
            print(f"Jarvis: I don't know this app ({app_name}). Please add it.")
    except Exception as e:
        print(f"Jarvis: Error closing {app_name} -> {e}")

def add_app(app_name, app_path):
    global APPS
    try:
        APPS[app_name.lower()] = app_path
        save_apps(APPS)
        print(f"Jarvis: Added {app_name} with path {app_path}")
    except Exception as e:
        print(f"Jarvis: Error adding {app_name} -> {e}")
