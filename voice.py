
# XVEN AI OFFLINE VOICE TEACHER

try:
    from plyer import tts

    def speak(message):
        print("XVEN AI:", message)
        tts.speak(message)

    print("===== XVEN AI VOICE =====")

    speak("Welcome to XVEN AI School.")
    speak("Today we are learning mathematics.")
    speak("Five plus five equals ten.")

except ImportError:
    print("Please install the plyer package.")
    print("Open Pydroid 3 Pip and install plyer.")
  
