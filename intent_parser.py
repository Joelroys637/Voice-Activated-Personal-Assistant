from skills import (
    tell_time, tell_date, get_weather, get_news, tell_joke, 
    get_system_info, search_wikipedia, open_website, set_reminder, check_reminders
)

def parse_and_execute(command):
    """
    Parses the command recognized from the user and maps it to the appropriate skill.
    Uses simple Keyword/NLP matching.
    """
    command = command.lower()
    
    if "time" in command:
        return tell_time()
    
    elif "date" in command:
        return tell_date()
        
    elif "weather" in command:
        # Simple extraction of city name. e.g., "what is the weather in london"
        parts = command.split("in")
        city = parts[1].strip() if len(parts) > 1 else "New York"
        return get_weather(city)
        
    elif "news" in command:
        return get_news()
        
    elif "joke" in command:
        return tell_joke()
        
    elif "system" in command or "cpu" in command or "memory" in command:
        return get_system_info()
        
    elif "wikipedia" in command or "who is" in command or "what is" in command:
        # Extract query
        query = command.replace("search wikipedia for", "") \
                       .replace("wikipedia", "") \
                       .replace("who is", "") \
                       .replace("what is", "").strip()
        if query:
            return search_wikipedia(query)
        return "What exactly do you want to safely search on Wikipedia?"
        
    elif "open" in command:
        # Extract website or app name
        site_name = command.replace("open", "").strip()
        return open_website(site_name)
        
    elif "set a reminder" in command or "remind me to" in command:
        # Extract task
        task = command.replace("set a reminder to", "") \
                      .replace("set a reminder", "") \
                      .replace("remind me to", "").strip()
        if task:
            return set_reminder(task)
        return "What should I remind you about?"
        
    elif "check reminder" in command or "read reminder" in command or "what are my reminders" in command:
        return check_reminders()
        
    elif "stop" in command or "exit" in command or "quit" in command or "goodbye" in command:
        return "GOODBYE"
        
    else:
        return "I'm not exactly sure what you mean. Could you please rephrase?"
