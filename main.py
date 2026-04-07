import time
import os
from config import ASSISTANT_NAME, WAKE_WORD
from speech_engine import SpeechEngine
from intent_parser import parse_and_execute

def greet_user(engine):
    """Greets the user depending on the time of the day."""
    hour = time.localtime().tm_hour
    if hour < 12:
        greeting = "Good morning"
    elif 12 <= hour < 18:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"
    
    engine.speak(f"{greeting}. I am {ASSISTANT_NAME}. How can I help you today?")

def main():
    print(f"--- Starting {ASSISTANT_NAME} ---")
    engine = SpeechEngine()
    greet_user(engine)
    
    while True:
        # Step 1: Capture voice command
        command = engine.listen()
        
        # If nothing was understood, loop back
        if not command:
            continue
            
        print(f"\nProcessing command: '{command}'")
        
        # Optional: Advanced Add-On: Wake word support
        # Uncomment below to enable continuous listening with a wake word
        # if WAKE_WORD not in command:
        #     continue
        # # Remove wake word to parse the actual command
        # command = command.replace(WAKE_WORD, "").strip()
        
        # Step 2: Parse intent and execute skill
        response = parse_and_execute(command)
        
        # Step 3: Assistant responds back
        if response == "GOODBYE":
            engine.speak("Goodbye! Have a great day.")
            break
            
        if response:
            engine.speak(response)

if __name__ == "__main__":
    main()
