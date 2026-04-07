import pyttsx3
import speech_recognition as sr

class SpeechEngine:
    def __init__(self):
        """Initializes the Text-to-Speech engine and Speech Recognizer."""
        self.engine = pyttsx3.init()
        voices = self.engine.getProperty('voices')
        
        # Set voice (0 for male, 1 for female typically)
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)
        
        # Set speaking rate
        self.engine.setProperty('rate', 170)
        
        self.recognizer = sr.Recognizer()

    def speak(self, text):
        """Converts text to speech."""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self, timeout=7, phrase_time_limit=5):
        """Listens to microphone using sounddevice and parses voice to text."""
        import sounddevice as sd
        from scipy.io.wavfile import write
        import tempfile
        import os

        print("Listening...")
        fs = 44100  # Sample rate
        seconds = phrase_time_limit if phrase_time_limit else 5  # Duration of recording
        
        try:
            # Record audio
            myrecording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
            sd.wait()  # Wait until recording is finished
            
            # Save to temporary WAV file
            temp_wav = tempfile.mktemp(suffix=".wav")
            write(temp_wav, fs, myrecording)
            
            # Read back using speech_recognition
            with sr.AudioFile(temp_wav) as source:
                print("Recognizing...")
                audio = self.recognizer.record(source)
                
            # Cleanup temp file
            if os.path.exists(temp_wav):
                os.remove(temp_wav)
                
            # Using Google Speech Recognition
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        except sr.UnknownValueError:
            print("Assistant couldn't understand audio.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            return None
        except Exception as e:
            print(f"Error during listening: {e}")
            return None
