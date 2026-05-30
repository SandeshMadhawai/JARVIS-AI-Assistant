import os
import ask_gemini
import speech_recognition as sr
import pyttsx3
import webbrowser #to open any site or something on web
import datetime
from genai import gemini
from genai import groq_client


def say(text):
    print(f"Jarvis : {text}")
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)  # 0 = male voice #1 = female voice
    engine.setProperty('rate', 155)  # speed (default 200, lower = slower)
    engine.setProperty('volume', 1.0)  # max volume
    engine.say(text)
    engine.runAndWait()
    # engine.stop()

def takeCommand():
    r = sr.Recognizer() #we created a recognizer
    with sr.Microphone() as source: # recognizer created with microphone , and microphone will work as a source
        r.pause_threshold = 1 #pause gap between user that is 1 sec (0.8 is bydefault if u comment out this)
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio , language = 'en-in')
        print(f"User said : {query}")
        return query
    except Exception as e:
        say("Sorry i could not understand your audio")
        return ""

say("Hello I am Jarvis , your A-I assistant")

chat_history = []

while True:
    print("Listening...")
    query = takeCommand().lower()
    query_lower = query.lower()

    if "exit" in query.lower() or "stop" in query.lower() or "goodbye" in query.lower():
        say("Goodbye sir")
        break

    handled = False

    sites = [
        ["youtube" , "https://www.youtube.com"] ,
        ["wikipedia" , "https://www.wikipedia.org"] ,
        ["google" , "https://www.google.com"] ,
        ["linkedin" , "https://www.linkedin.com"]
    ]

    for site in sites:
        if f"open {site[0].lower()}" in query.lower():
            say(f"Opening {site[0]}")
            print(f"Opening {site[0]}")
            webbrowser.open(site[1])
            handled = True
            break

    if  not handled and "open music" in query.lower():
        music_path = "C:/Users/SANDESH/Downloads/lightbeatsmusic-joyful-rhythm-walk-funk-513936.mp3"
        say(f"Opening {music_path}")
        print("Opening music")
        os.startfile(music_path)
        handled = True

    if  not handled and "the time" in query.lower():
        # currrent_time = datetime.datetime.now().strftime("%H-%M-%S")
        # say(f"the  time is {currrent_time}")
        hour = datetime.datetime.now().strftime("%H")
        minutes = datetime.datetime.now().strftime("%M")
        seconds = datetime.datetime.now().strftime("%S")
        say(f"the time is {hour} hours {minutes} minutes {seconds} seconds")
        handled = True

    if  not handled and "open camera" in query.lower():
        say("opening Camera..")
        os.system("start microsoft.windows.camera:")
        handled = True



    if query != "":
        print("Recognizing..")

    #chat history

    if not handled:
        chat_history.append(f"User: {query}")

        prompt = "\n".join(chat_history)

        response = gemini(prompt)

        chat_history.append(f"Assistant: {response}")
        say(response)





    # if "open whatsapp" in query.lower():
    #     say("opening whatsapp..")
    #     os.system(" whatsapp app path")
    #
    # 





