import time
import platform
from datetime import datetime
import os
import pygame
import random

# === SETTINGS ===
lock_in_minutes = 45
lock_in_seconds = lock_in_minutes * 60
sound_folder = os.path.abspath("sounds")  # Folder containing .mp3 and .ogg files

# === SETUP ===
pygame.init()
pygame.mixer.init()

def play_sound():
    try:
        # Get all .mp3 and .ogg files from the folder
        sound_files = [f for f in os.listdir(sound_folder) if f.endswith((".mp3", ".ogg"))]
        if not sound_files:
            raise FileNotFoundError("No .mp3 or .ogg files found in the sounds folder.")
        
        # Randomly pick one
        selected = random.choice(sound_files)
        sound_path = os.path.join(sound_folder, selected)

        pygame.mixer.music.load(sound_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.5)
    except Exception as e:
        with open("omad_error_log.txt", "a") as f:
            f.write(f"[{datetime.now()}] Error playing sound: {e}\n")

def notify(title, message):
    if platform.system() == "Windows":
        try:
            from win10toast import ToastNotifier
            toaster = ToastNotifier()
            toaster.show_toast(title, message, duration=10)
        except Exception as e:
            with open("omad_error_log.txt", "a") as f:
                f.write(f"[{datetime.now()}] Notification error: {e}\n")

def alert(title, message):
    notify(title, message)
    play_sound()

# === MAIN LOOP ===
try:
    while True:
        current_time = datetime.now().strftime("%H:%M")
        alert("OMAD LOCK-IN", f"{current_time} – No food. Focus now.")
        time.sleep(lock_in_seconds)
        current_time = datetime.now().strftime("%H:%M")
        alert("LOCK-IN COMPLETE", f"{current_time} – Reset or push more.")
        time.sleep(5)
except Exception as e:
    with open("omad_error_log.txt", "a") as f:
        f.write(f"[{datetime.now()}] CRITICAL ERROR:\n{e}\n")
