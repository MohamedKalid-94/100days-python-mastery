# Day 50 - Weather Dashboard App
# Concept: Review Project - combining Tkinter (Day29-35) + APIs (Day19)
# Goal: No new concept today - this is a practice project that combines
#       skills from earlier days into one polished, real application

# Requires: pip install requests

import tkinter as tk
from tkinter import messagebox
import requests

window = tk.Tk()
window.title("Weather Dashboard")
window.geometry("400x400")
window.configure(bg="#eaf4fb")

# ============================================================
# Layout - reusing Tkinter patterns from Day29-35
# ============================================================
title_label = tk.Label(window, text="Weather Dashboard", font=("Arial", 18, "bold"), bg="#eaf4fb")
title_label.pack(pady=15)

input_frame = tk.Frame(window, bg="#eaf4fb")
input_frame.pack(pady=5)

city_entry = tk.Entry(input_frame, width=25, font=("Arial", 12))
city_entry.pack(side="left", padx=5)
city_entry.insert(0, "Bengaluru")   # a sensible default so the app isn't empty on first look

# --- Result display area - starts empty, filled in after a search ---
result_frame = tk.Frame(window, bg="white", relief="groove", borderwidth=2)
result_frame.pack(pady=20, padx=20, fill="both", expand=True)

city_result_label = tk.Label(result_frame, text="", font=("Arial", 16, "bold"), bg="white")
city_result_label.pack(pady=(15, 5))

temp_label = tk.Label(result_frame, text="", font=("Arial", 32), bg="white")
temp_label.pack(pady=5)

condition_label = tk.Label(result_frame, text="", font=("Arial", 14), bg="white")
condition_label.pack(pady=5)

details_label = tk.Label(result_frame, text="", font=("Arial", 11), bg="white", justify="left")
details_label.pack(pady=10)

status_label = tk.Label(window, text="", font=("Arial", 9), bg="#eaf4fb", fg="gray")
status_label.pack(pady=5)


# ============================================================
# Fetching logic - reusing the pattern from Day19
# ============================================================
def get_weather(city_name):
    url = f"https://wttr.in/{city_name}?format=j1"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    current = data["current_condition"][0]

    return {
        "city": city_name,
        "temperature_C": current["temp_C"],
        "feels_like_C": current["FeelsLikeC"],
        "condition": current["weatherDesc"][0]["value"],
        "humidity": current["humidity"],
        "wind_speed": current["windspeedKmph"],
    }


def search_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Missing City", "Please enter a city name.")
        return

    status_label.config(text="Fetching weather data...")
    window.update()   # forces the label to update immediately, before the request finishes

    try:
        weather = get_weather(city)
    except requests.exceptions.RequestException:
        messagebox.showerror("Error", f"Could not fetch weather for '{city}'. Check the city name or your connection.")
        status_label.config(text="")
        return

    # --- Updating all the result widgets with the fetched data ---
    city_result_label.config(text=weather["city"].title())
    temp_label.config(text=f"{weather['temperature_C']}°C")
    condition_label.config(text=weather["condition"])
    details_label.config(
        text=(
            f"Feels like: {weather['feels_like_C']}°C\n"
            f"Humidity: {weather['humidity']}%\n"
            f"Wind speed: {weather['wind_speed']} km/h"
        )
    )
    status_label.config(text="")


search_button = tk.Button(input_frame, text="Get Weather", command=search_weather)
search_button.pack(side="left", padx=5)

# --- Enter key support, like earlier GUI days ---
city_entry.bind("<Return>", lambda event: search_weather())

# --- Automatically load the default city's weather when the app opens ---
search_weather()

window.mainloop()