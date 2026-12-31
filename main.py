
import tkinter as tk
from tkinter import messagebox
import requests
import os
from pathlib import Path
from dotenv import load_dotenv

# Load API key from .env file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

API_KEY = os.getenv("API_KEY")

# Function to search weather
def search_weather():

    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning(
            "Warning",
            "Please enter city name!"
        )
        return

    if not API_KEY:
        messagebox.showerror(
            "API Error",
            "API Key not found! Check your .env file."
        )
        return

    result_label.config(
        text="Loading weather details..."
    )
    root.update_idletasks()

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 200:

            data = response.json()

            city_name = data["name"]
            country = data["sys"]["country"]
            temperature = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            weather = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]

            result_label.config(
                text=(
                    f"City: {city_name}, {country}\n\n"
                    f"Temperature: {temperature} °C\n"
                    f"Feels Like: {feels_like} °C\n"
                    f"Humidity: {humidity}%\n"
                    f"Weather: {weather.title()}\n"
                    f"Wind Speed: {wind_speed} m/s"
                )
            )

        else:
            error_message = response.json().get(
                "message",
                "Unable to get weather details."
            )

            result_label.config(
                text="Weather details not available."
            )

            messagebox.showerror(
                "Weather Error",
                error_message
            )

    except requests.exceptions.Timeout:
        messagebox.showerror(
            "Error",
            "Request timed out. Please try again."
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Connection Error",
            "Please check your internet connection."
        )

    except (KeyError, IndexError, ValueError):
        messagebox.showerror(
            "Error",
            "Unable to read weather data."
        )


# Main Window
root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("500x520")
root.config(bg="#EAF4FF")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="WEATHER FORECAST APP",
    font=("Arial", 21, "bold"),
    bg="#EAF4FF",
    fg="#1E3A5F"
)
heading.pack(pady=30)

# City Label
city_label = tk.Label(
    root,
    text="Enter City Name:",
    font=("Arial", 13),
    bg="#EAF4FF",
    fg="#333333"
)
city_label.pack(pady=5)

# City Entry
city_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25,
    justify="center"
)
city_entry.pack(pady=10)

# Search Button
search_button = tk.Button(
    root,
    text="Search Weather",
    font=("Arial", 12, "bold"),
    bg="#2878C8",
    fg="white",
    activebackground="#1E5F9E",
    command=search_weather
)
search_button.pack(pady=15)

# Result Heading
result_heading = tk.Label(
    root,
    text="Weather Details",
    font=("Arial", 15, "bold"),
    bg="#EAF4FF",
    fg="#1E3A5F"
)
result_heading.pack(pady=10)

# Result Label
result_label = tk.Label(
    root,
    text="Enter a city and click Search Weather",
    font=("Arial", 12),
    bg="#EAF4FF",
    fg="#1E3A5F",
    justify="left",
    wraplength=400
)
result_label.pack(pady=15)

# Footer
footer = tk.Label(
    root,
    text="Powered by OpenWeatherMap",
    font=("Arial", 9),
    bg="#EAF4FF",
    fg="gray"
)
footer.pack(side="bottom", pady=15)

# Run Application
root.mainloop()
