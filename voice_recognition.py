import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import threading
import os
from datetime import datetime
from pathlib import Path

def ensure_folder():
    # Create Documents/Recognized text if missing
    docs = Path.home() / "Documents" / "Recognized text"
    docs.mkdir(parents=True, exist_ok=True)
    return docs

def save_text(text):
    folder = ensure_folder()
    filename = folder / f"recognized_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    messagebox.showinfo("Saved", f"Saved to:\n{filename}")

def transcribe_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="Listening...", fg="green")
        window.update()
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, text)
        save_text(text)
        status_label.config(text="Saved successfully!", fg="green")
    except sr.UnknownValueError:
        status_label.config(text="Could not understand audio", fg="red")
    except sr.RequestError:
        status_label.config(text="API connection error", fg="red")

def start_recording():
    threading.Thread(target=transcribe_speech).start()

# GUI setup
window = tk.Tk()
window.title("Voice Recognitio")
window.geometry("420x350")
window.configure(bg="#F2F2F2")
window.resizable(True, True)

title = tk.Label(window, text="🎙️ Voice Recognition", font=("Segoe UI", 18, "bold"), bg="#F2F2F2")
title.pack(pady=15)

record_button = tk.Button(window, text="Start Recording", command=start_recording,
                          font=("Segoe UI", 12, "bold"), bg="#0078D7", fg="white",
                          relief="flat", bd=0, padx=20, pady=10)
record_button.pack(pady=10)
record_button.config(highlightthickness=0)

output_text = tk.Text(window, height=8, width=48, wrap="word", font=("Segoe UI", 10))
output_text.pack(pady=10)

status_label = tk.Label(window, text="Click 'Start Recording' to begin.", fg="gray", bg="white"
)
status_label.pack(pady=5)

window.mainloop()
