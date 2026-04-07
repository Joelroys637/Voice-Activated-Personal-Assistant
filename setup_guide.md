# Voice-Activated Personal Assistant Setup Guide

Welcome to your new Voice-Activated Personal Assistant! Follow these steps to get everything running.

## 1. Prerequisites
You need Python installed on your system.
For `PyAudio` (required for microphone access by `SpeechRecognition`), it sometimes requires special installation depending on the OS, but standard `pip install` usually works on Windows.

## 2. Install Dependencies
Open your terminal in the project directory (`e:/internship/Qskill/task 2`) and run the following command to install all the necessary packages:

```bash
pip install -r requirements.txt
```

Alternatively, you can manually install the required packages:

```bash
pip install SpeechRecognition pyttsx3 PyAudio requests pyjokes psutil wikipedia
```

## 3. Configuration (API Keys)
To enable the Weather and News features, you'll need free API keys.
1. Open `config.py` in your text editor.
2. **Weather API:** Go to [OpenWeatherMap](https://openweathermap.org/api), sign up, get your free API key, and paste it to `OPENWEATHER_MAP_API_KEY`.
3. **News API:** Go to [News API](https://newsapi.org/), sign up, and copy your API key to `NEWS_API_KEY`.

*(The assistant will still work for other commands if you don't provide these keys, it will just verbally inform you that the keys are missing if you ask for weather or news).*

## 4. How to Run
In the same directory, run:

```bash
python main.py
```

It will initialize the system, greet you, and then print `Listening...` when it's ready for your command. 

---

## 5. Voice Command Examples to Test
Here are examples of natural phrases you can say to test each feature:

- **Greeting / Time & Date**
  - *"What time is it?"*
  - *"Tell me the date"*
- **System Information**
  - *"What is my system usage?"*
  - *"Check CPU usage"*
- **Weather** (Requires API Key)
  - *"What is the weather in London?"*
  - *"Tell me the weather in Tokyo"*
- **News** (Requires API Key)
  - *"Read the news"*
  - *"What are the latest news headlines?"*
- **Reminders**
  - *"Set a reminder to buy groceries"*
  - *"Remind me to call John"*
  - *"Check reminders"*, *"What are my reminders?"*
- **Entertainment**
  - *"Tell me a joke"*
- **Web & Information Search**
  - *"Search Wikipedia for Albert Einstein"*
  - *"Who is Elon Musk"*
  - *"Open YouTube"*
  - *"Open Google"*
- **Exiting**
  - *"Goodbye"*
  - *"Stop program"*

## Architecture Overview
- **`main.py`**: The central loop of the assistant. It coordinates listening, intent matching, and speaking text back.
- **`speech_engine.py`**: A wrapper module encapsulating the complexity of Text-to-Speech (`pyttsx3`) and Speech-to-Text (`SpeechRecognition`).
- **`skills.py`**: Modular functions representing the "skills" of the assistant (weather fetching, wikipedia searching, etc.).
- **`intent_parser.py`**: Maps spoken natural language back to specific skills.
- **`config.py`**: A simple constant store for names, wake words, and API Keys.
