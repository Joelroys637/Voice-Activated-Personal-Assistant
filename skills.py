import datetime
import webbrowser
import requests
import pyjokes
import psutil
import wikipedia
import os
from config import OPENWEATHER_MAP_API_KEY, NEWS_API_KEY

def tell_time():
    """Returns the current time in a readable format."""
    now = datetime.datetime.now()
    return now.strftime("The current time is %I:%M %p")

def tell_date():
    """Returns the current date in a readable format."""
    today = datetime.date.today()
    return today.strftime("Today is %B %d, %Y")

def get_weather(city="London"):
    """Fetches the current weather for a specified city using OpenWeatherMap API."""
    if not OPENWEATHER_MAP_API_KEY or OPENWEATHER_MAP_API_KEY == "YOUR_API_KEY_HERE" or OPENWEATHER_MAP_API_KEY == "YOUR_OPENWEATHER_API_KEY":
        return "Please set your Open Weather Map API key in the config file to use this feature."
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_MAP_API_KEY}&units=metric"
    try:
        res = requests.get(url).json()
        if res.get("cod") != 200:
            return "Sorry, I couldn't find the weather for that location."
        
        weather_description = res["weather"][0]["description"]
        temperature = res["main"]["temp"]
        return f"The weather in {city} is {weather_description} with a temperature of {temperature} degrees Celsius."
    except Exception as e:
        return "There was an error retrieving the weather information."

def get_news():
    """Fetches top US headlines from NewsAPI."""
    if not NEWS_API_KEY or NEWS_API_KEY == "YOUR_API_KEY_HERE" or NEWS_API_KEY == "YOUR_NEWS_API_KEY":
        return "Please set your News API key in the config file to use this feature."
        
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
    try:
        res = requests.get(url).json()
        articles = res.get("articles", [])[:3]
        if articles:
            headlines = [article["title"] for article in articles]
            return "Here are the top headlines: " + ". ".join(headlines)
        return "I couldn't find any news at the moment."
    except Exception as e:
        return "There was an error retrieving the news."

def tell_joke():
    """Returns a random programming joke."""
    return pyjokes.get_joke()

def get_system_info():
    """Returns CPU and RAM usage."""
    cpu_usage = psutil.cpu_percent()
    ram_usage = psutil.virtual_memory().percent
    return f"CPU usage is at {cpu_usage} percent, and RAM usage is at {ram_usage} percent."

def search_wikipedia(query):
    """Searches Wikipedia for a given query and returns a summary."""
    try:
        results = wikipedia.summary(query, sentences=2)
        return f"According to Wikipedia: {results}"
    except wikipedia.exceptions.DisambiguationError:
        return "There are too many results for that query. Please be more specific."
    except Exception:
        return "I couldn't find anything on Wikipedia for that."

def open_website(site_name):
    """Opens a common website in the default browser based on its name."""
    sites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://www.github.com",
        "stackoverflow": "https://www.stackoverflow.com",
        "gmail": "https://mail.google.com"
    }
    site_name = site_name.lower().strip()
    
    if site_name in sites:
        webbrowser.open(sites[site_name])
        return f"Opening {site_name}"
    else:
        # Fallback to Google Search
        webbrowser.open(f"https://www.google.com/search?q={site_name}")
        return f"Searching for {site_name} on Google"

# Simple in-memory reminder storage
reminders = []

def set_reminder(task):
    """Saves a reminder."""
    reminders.append(task)
    return f"I have set a reminder for: {task}"

def check_reminders():
    """Returns all set reminders."""
    if not reminders:
        return "You have no reminders at the moment."
    return "Your reminders are: " + ", ".join(reminders)
