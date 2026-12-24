# Day 58 - Pomodoro Timer
# Concept: Review Project - a GUI timer app combining Tkinter (Day29-35)
# with time-based logic, using window.after() for scheduling instead of
# time.sleep() (which would freeze the whole GUI - an important distinction).

import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Pomodoro Timer")
window.geometry("350x400")
window.configure(bg="#f0e6f6")

# --- Default durations (in minutes), changeable via the settings below ---
WORK_MINUTES = 25
SHORT_BREAK_MINUTES = 5
LONG_BREAK_MINUTES = 15

# --- State tracked across the running timer ---
remaining_seconds = 0
timer_running = False
current_session = "Work"
pomodoro_count = 0
timer_id = None   # needed so we can CANCEL a scheduled .after() call


title_label = tk.Label(window, text="Pomodoro Timer", font=("Arial", 20, "bold"), bg="#f0e6f6")
title_label.pack(pady=15)

session_label = tk.Label(window, text="Ready to start", font=("Arial", 14), bg="#f0e6f6")
session_label.pack(pady=5)

time_label = tk.Label(window, text="25:00", font=("Arial", 48, "bold"), bg="#f0e6f6", fg="#6a1b9a")
time_label.pack(pady=20)

count_label = tk.Label(window, text="Completed Pomodoros: 0", font=("Arial", 11), bg="#f0e6f6")
count_label.pack()


def format_time(seconds):
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"


def update_timer():
    global remaining_seconds, timer_id

    if remaining_seconds <= 0:
        handle_session_end()
        return

    time_label.config(text=format_time(remaining_seconds))
    remaining_seconds -= 1

    # --- window.after(ms, function) schedules a function to run LATER, ---
    # --- WITHOUT blocking the GUI - unlike time.sleep(), which would freeze everything ---
    timer_id = window.after(1000, update_timer)   # call this function again in 1000ms


def handle_session_end():
    global current_session, pomodoro_count, timer_running

    timer_running = False
    messagebox.showinfo("Time's up!", f"{current_session} session finished!")

    if current_session == "Work":
        pomodoro_count += 1
        count_label.config(text=f"Completed Pomodoros: {pomodoro_count}")

        # --- Every 4th pomodoro gets a LONG break instead of a short one ---
        if pomodoro_count % 4 == 0:
            start_session("Long Break", LONG_BREAK_MINUTES)
        else:
            start_session("Short Break", SHORT_BREAK_MINUTES)
    else:
        start_session("Work", WORK_MINUTES)


def start_session(session_name, minutes):
    global current_session, remaining_seconds

    current_session = session_name
    remaining_seconds = minutes * 60
    session_label.config(text=f"{session_name} - Press Start")
    time_label.config(text=format_time(remaining_seconds))


def start_timer():
    global timer_running

    if not timer_running:
        timer_running = True
        session_label.config(text=f"{current_session} in progress...")
        update_timer()


def pause_timer():
    global timer_running, timer_id

    timer_running = False
    # --- window.after_cancel() stops a scheduled .after() call ---
    # Without this, pausing wouldn't actually work - the old scheduled
    # call would keep firing in the background even after "pausing".
    if timer_id is not None:
        window.after_cancel(timer_id)

    session_label.config(text=f"{current_session} - Paused")


def reset_timer():
    global timer_running, timer_id

    timer_running = False
    if timer_id is not None:
        window.after_cancel(timer_id)

    start_session("Work", WORK_MINUTES)
    session_label.config(text="Ready to start")


# --- Buttons ---
button_frame = tk.Frame(window, bg="#f0e6f6")
button_frame.pack(pady=15)

start_button = tk.Button(button_frame, text="Start", width=8, command=start_timer)
start_button.pack(side="left", padx=5)

pause_button = tk.Button(button_frame, text="Pause", width=8, command=pause_timer)
pause_button.pack(side="left", padx=5)

reset_button = tk.Button(button_frame, text="Reset", width=8, command=reset_timer)
reset_button.pack(side="left", padx=5)

# --- Initialize the first session ---
start_session("Work", WORK_MINUTES)

# --- Cancel any running timer cleanly when the window is closed ---
def on_close():
    if timer_id is not None:
        window.after_cancel(timer_id)
    window.destroy()

window.protocol("WM_DELETE_WINDOW", on_close)

window.mainloop()