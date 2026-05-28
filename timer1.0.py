import tkinter as tk
from tkinter import messagebox
import time
import threading

MAX_SECONDS = 10 * 24 * 60 * 60  # 10 days
MIN_SECONDS = 1

running = False

def start_timer():
    global running

    try:
        seconds = int(entry.get())

        if seconds < MIN_SECONDS:
            messagebox.showerror("Error", "Minimum is 1 second")
            return

        if seconds > MAX_SECONDS:
            messagebox.showerror("Error", "Maximum is 10 days")
            return

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    if running:
        return

    running = True
    threading.Thread(target=countdown, args=(seconds,), daemon=True).start()

def countdown(seconds):
    global running

    while seconds >= 0 and running:
        days = seconds // 86400
        hours = (seconds % 86400) // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60

        timer_text.set(f"{days}d {hours:02}:{minutes:02}:{secs:02}")

        time.sleep(1)
        seconds -= 1

    if running:
        timer_text.set("TIME UP!")
        messagebox.showinfo("Timer", "Time is up!")

    running = False

def stop_timer():
    global running
    running = False
    timer_text.set("Stopped")

root = tk.Tk()
root.title("Python Timer")
root.geometry("350x200")

title = tk.Label(root, text="Enter seconds (1 to 864000)", font=("Arial", 12))
title.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=5)

start_button = tk.Button(root, text="Start Timer", command=start_timer)
start_button.pack(pady=5)

stop_button = tk.Button(root, text="Stop Timer", command=stop_timer)
stop_button.pack(pady=5)

timer_text = tk.StringVar()
timer_text.set("0d 00:00:00")

timer_label = tk.Label(root, textvariable=timer_text, font=("Consolas", 24))
timer_label.pack(pady=20)

root.mainloop()
