import speech_recognition as sr
import webbrowser
import pyttsx3
import song
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

recogniser = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "Enter your API key here"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text, lang='en')
    tts.save("temp.mp3")
    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.stop()
    pygame.mixer.quit()

    # Now delete the file safely
    try:
        os.remove("temp.mp3")
    except PermissionError:
        pass 

def aiProcess(command):
    client = OpenAI(api_key="your_api_key_here")
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo", 
        messages=[
            {"role": "system", "content": "You are an AI, skilled in general tasks. Give short and precise answers."},
            {"role": "user", "content": command}
        ]
    )
    return completion.choices[0].message["content"]

def processCommand(c):
    if "open google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in c.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in c.lower():
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")
    elif "open twitter" in c.lower():
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")
    elif "open whatsapp" in c.lower():
        speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ", 1)[1]
        link = musicLibrary.music.get(song)
        if link:
            webbrowser.open(link)
            speak(f"Playing {song}")
        else:
            speak("Sorry, I couldn't find that song.")
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles[:5]:   # read top 5 news
                speak(article['title'])
    else:
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    speak("Initializing Ultron....")
    while True:
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Yes Sir, I am listening...")
                audio = recogniser.listen(source, timeout=5, phrase_time_limit=5)
        except Exception as e:
            print(f"Microphone error: {e}")
            continue

        print("Listening...")
        try:
            word = recogniser.recognize_google(audio)
            if word.lower() == "hey ultron":
                speak("Hello Sir, How can I help you?")
                with sr.Microphone() as source:
                    print("Ultron Activated...")
                    audio = recogniser.listen(source, timeout=5, phrase_time_limit=5)
                    command = recogniser.recognize_google(audio)
                    processCommand(command)
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
        except Exception as e:
            print(f"Error: {e}")
