'''import speech_recognition as sr

r=sr.Recognizer()
with sr.Microphone() as source:
    print("Speak now...")
    try:
        audio = r.listen(source, timeout=10)
        text = r.recognize_google(audio)
        print(" You said:",text)
    except sr.UnknownValueError:
        print(" Sorry,could not understand audio.")


import speech_recognition as sr
y=sr.Recognizer()
with sr.Microphone() as source:
    print("speak now............")
    try:
        s=y.listen(source,timeout=5)
        text=y.recognize_google(s)
        print("you said:",text)
        if "Gowtham" in text:
           print("name:gowthAm,age:17")
        elif "Arul" in text:
            print("name:arul,age:17")
        else:
            print(text)
        
        
    except sr.UnknownValueError:
        print("nee pesurathu kekula")



import pyttsx3

text_to_speak ="9ji9ji9jijii"

# Initialize the engine
engine = pyttsx3.init()

# Set properties (optional)
engine.setProperty('rate', 150)  # Speed of speech (words per minute)
engine.setProperty('volume', 1.0) # Volume (0.0 to 1.0)

# Convert text to speech
engine.say(text_to_speak)

# Play the speech
engine.runAndWait()

import pyttsx3

a="gow"
b=pyttsx3.init()

b.setProperty("rate",150)
b.setProperty("volume",1.0)

b.say(a)

b.runAndWait()

import speech_recognition as sr

r=sr.Recognizer()
with sr.Microphone() as so:
    print("pesu da.....")
    try:
        a=r.listen(so,timeout=10)
        t=r.recognize_google(a)
        print("pessi muduchitan:",t)
    except sr.UnknownValueError:
        print("sry pa ollunga kekula")



    
import pyttsx3
import speech_recognition as sr
import webbrowser as wb


def speak(text_to_speak):
    engine = pyttsx3.init()
    engine.say(text_to_speak)
    engine.runAndWait()

def voice():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now...")
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError: 
            return "Sorry, could not understand audio."
        except sr.RequestError: 
            return " Could not request results from Google Speech Recognition service."

text=voice()
print(text)
if text=="hello":
    speak("hello, welcome to livewire")
elif "google" in text.lower():
    wb.open("https://www.google.com/search?q="+text)
import pyttsx3 
import speech_recognition as sr
def speak(text_to_speak):
    a=pyttsx3.init()
    a.setProperty('rate',200)
    a.setProperty('volume',1.0)
    a.say(text_to_speak)
    a.runAndWait()
def voice():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("pesu da....")
        try:
            a=r.listen(source,timeout=5)
            t=r.recognize_google(a)
            return(t)
        except sr.UnknownValueError:
           return("nee pesurathu kekula")
text=voice()
print(text)
if text=="how are you":
    speak("iam fine")
elif text=="where are you from":
    speak("iam from earth")
elif text=="what is your favourite food":
    speak("my favourite food biriyani")
elif text==("what is your favourite colour"):
    speak("my favourite colour is black")'''



#qrcode

import qrcode
a=qrcode.make("hohohhoohhohohoho")
a.save("qrcode.jpeg")

