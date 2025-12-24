import speech_recognition as sr

class VoiceRecognizer:
    """
    Interface for the Speech-to-Text (STT) NLP pipeline.
    Manages audio capture, noise reduction, and API calls to the inference engine.
    """
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen_and_recognize(self, attempts=3):
        """
        Captures audio stream and performs ASR (Automatic Speech Recognition).
        
        Args:
            attempts (int): Retry limit for failed recognition events.
            
        Returns:
            str | None: The transcribed text string or None if confidence low/failed.
        """
        for attempt in range(attempts):
            try:
                with sr.Microphone() as source:
                    print(f"[NLP] Listening... (Attempt {attempt + 1}/{attempts})")
                    # Dynamically adjust energy threshold for ambient noise
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    
                    # Capture audio buffer
                    audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=3)
                    
                    # Send to Google Speech Recognition API (HMM/DNN models)
                    command = self.recognizer.recognize_google(audio).lower()
                    print(f"[NLP] Inference Result: '{command}'")
                    return command

            except sr.WaitTimeoutError:
                print("[NLP] Timeout: No speech detected.")
            except sr.UnknownValueError:
                print("[NLP] Error: Model could not map audio to text (Low Confidence).")
            except sr.RequestError as e:
                print(f"[NLP] API Error: {e}")
            
        return None
