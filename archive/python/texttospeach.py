import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')

engine.setProperty('voice', voices[1].id)

# Text to be spoken
text = "We are going to see many things we have never seen before."

# Instruct the engine to speak the text
engine.say(text)

# Run the speech synthesis and wait for it to complete
engine.runAndWait()