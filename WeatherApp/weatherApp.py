import tkinter as tk
import requests
import time
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Background based on weather
weather_colors = {
    "clear": "#ffeaa7",
    "rain": "#74b9ff",
    "snow": "#dfe6e9",
    "thunderstorm": "#636e72",
    "clouds": "#b2bec3"
}
weather_icons = {
    "clear": "☀️",
    "rain": "🌧️",
    "snow": "❄️",
    "thunderstorm": "⛈️",
    "clouds": "☁️"
}

def set_bg(target_color):
    canvas.configure(bg=target_color)


def set_weather_theme(condition):
    condition = condition.lower()

    for key in weather_colors:
        if key in condition:
            set_bg(weather_colors[key])
            icon_label.config(text=weather_icons[key])
            return

    set_bg("#dff6ff")
    icon_label.config(text="🌤️")
    
# Button animation
def on_enter(e):
    search_btn.config(bg="#74b9ff", cursor="hand2")

def on_leave(e):
    search_btn.config(bg="#4da3ff", cursor="")
    
    
# Weather data from API
def getWeather(event=None):
    city = textfield.get().strip()
    if city == "":
        label1.config(text="Choose a city")
        label2.config(text="")
        return
    api = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    
    #Accessing items in the json file inside its main
    response = requests.get(api)
    json_data = response.json()

    if response.status_code != 200:
        label1.config(text="City not found")
        label2.config(text="Check spelling and try again")
        return

    condition = json_data["weather"][0]["main"]
    temp = int(json_data["main"]["temp"] - 273.15)
    min_temp = int(json_data["main"]["temp_min"] - 273.15)
    max_temp = int(json_data["main"]["temp_max"] - 273.15) 
    pressure = json_data["main"]["pressure"] 
    humidity = json_data["main"]["humidity"] 
    wind = json_data['wind']['speed']
    timezone = json_data["timezone"]
    sunrise = time.strftime("%H:%M", time.gmtime(json_data["sys"]["sunrise"] + timezone)) 
    sunset = time.strftime("%H:%M", time.gmtime(json_data["sys"]["sunset"] + timezone))
    
    set_weather_theme(condition)

    label1.config(text=f"{temp}°C")
    condition_label.config(text=condition)

    final_data = (
        f"Min: {min_temp}°C    Max: {max_temp}°C\n"
        f"Humidity: {humidity}%   Pressure: {pressure} mb\n"
        f"Wind speed: {wind} m/s\n"
        f"Sunrise: {sunrise}   Sunset: {sunset}"
    )

    label2.config(text=final_data)
    
    

# UI 
canvas = tk.Tk()
canvas.geometry("500x600")
canvas.title("Weather App")
canvas.configure(bg="#dff6ff")

title_font = ("Arial", 24, "bold")
temp_font = ("Arial", 44, "bold")
condition_font = ("Arial", 18)
info_font = ("Arial", 13)

card = tk.Frame(canvas, bg="white")
card.place(relx=0.5, rely=0.5, anchor="center", width=420, height=520)

title = tk.Label(card, text="Weather App", font=title_font, bg="white", fg="#3a7ca5")
title.pack(pady=(20, 5))

icon_label = tk.Label(card, text="🌤️", justify="center", font=("Arial", 40), bg="white")
icon_label.pack()

placeholder = tk.Label(
    card,
    text="Enter a city name and press Search",
    font=("Arial", 12),
    bg="white",
    fg="#666"
)
placeholder.pack(pady=(0, 10))

textfield = tk.Entry(
    card,
    justify='center',
    font=("Arial", 16),
    width=20,
    bd=0,
    bg="#eef7fb",
)
textfield.pack(pady=5, ipady=8)
textfield.focus()
textfield.bind("<Return>", getWeather)

search_btn = tk.Button(
    card,
    text="Search",
    font=("Arial", 12, "bold"),
    bg="#4da3ff",
    fg="white",
    bd=0,
    padx=20,
    pady=6,
    command=getWeather
)
search_btn.pack(pady=10)
search_btn.bind("<Enter>", on_enter)
search_btn.bind("<Leave>", on_leave)

label1 = tk.Label(card, font=temp_font, bg="white", fg="#2a6f97")
label1.pack(pady=(15, 0))

condition_label = tk.Label(card, font=condition_font, bg="white", fg="#555")
condition_label.pack(pady=(0, 10))

label2 = tk.Label(
    card,
    font=info_font,
    bg="white",
    fg="#444",
    justify="center",
    wraplength=360
)
label2.pack(pady=10)

canvas.mainloop()