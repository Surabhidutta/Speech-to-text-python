import speech_recognition as sr

# create recognizer
recognizer = sr.Recognizer()

# load audio file
with sr.AudioFile("audio.wav") as source:
    print("Listening...")
    audio = recognizer.record(source)

# convert speech to text
try:
    text = recognizer.recognize_google(audio)
    print("\nTranscription:")
    print(text)

except sr.UnknownValueError:
    print("Could not understand audio")

except sr.RequestError:
    print("Internet problem or API unavailable")