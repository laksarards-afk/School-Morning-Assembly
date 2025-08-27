import tkinter as tk
from tkinter import filedialog
import pygame

# Initialize pygame mixer
pygame.mixer.init()

# Create main window
window = tk.Tk()
window.title("Assembly Music Player")
window.geometry("400x300")

# Load song
def load_song():
    file_path = filedialog.askopenfilename(filetypes=[("MP3 Files", "*.mp3")])
    if file_path:
        pygame.mixer.music.load(file_path)
        song_label.config(text=f"Selected: {file_path.split('/')[-1]}")

# Play song
def play_song():
    pygame.mixer.music.play()

# Stop song
def stop_song():
    pygame.mixer.music.stop()

# Volume control
def set_volume(val):
    volume = float(val)
    pygame.mixer.music.set_volume(volume)

# UI Elements
song_label = tk.Label(window, text="No song selected")
song_label.pack(pady=10)

load_button = tk.Button(window, text="Upload Song", command=load_song)
load_button.pack()

play_button = tk.Button(window, text="Play", command=play_song)
play_button.pack()

stop_button = tk.Button(window, text="Stop", command=stop_song)
stop_button.pack()

volume_slider = tk.Scale(window, from_=0, to=1, resolution=0.1, orient=tk.HORIZONTAL, label="Volume", command=set_volume)
volume_slider.set(0.5)
volume_slider.pack()

window.mainloop()