import win32com.client
# import speech_recognition as sr
import webbrowser
import datetime
import pywhatkit as kit
import news_api

speker = win32com.client.Dispatch("SAPI.SpVoice")

# def takeCommand():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         r.pause_threshold = 1
#         audio = r.listen(source)
#         query = r.recognize_google(audio, language='en-in')
#         print(f"say {query}")
#         speker.Speak(query)
#         return query

def takeCommandKeyB():
    user_input = input("You: ")
    return user_input

if __name__ == "__main__":
    wish = 'good afternoon, i am Friday, how can i help you?'
    q_n = 'anything eals, sir'
    speker.Speak(wish)
    while True:
        print("listening...")
        query =  takeCommandKeyB()
        # speker.Speak(query)
        sites = [["youtube", "https://www.youtube.com"], ["wikipedia", "https://www.wikipedia.com"], ["facebook", "https://www.facebook.com"], ["google", "https://www.google.com"]]
        for site in sites:
            if f"open {site[0]}" in query.lower():
                speker.Speak(f"opening {site[0]}")
                print(f"opening {site[0]}")
                webbrowser.open(site[1])
                speker.Speak(q_n)

        if "play" in query.lower():
            query = query.replace("play", "")
            try:
                speker.Speak(f"playing {query}")
                kit.playonyt(query)
                speker.Speak(q_n)
            except Exception as e:
                print(e)

        elif "the time" in query.lower():
            time = datetime.datetime.now().strftime("%H:%M")
            speker.Speak(f"time is {time}")
            print(f"time is {time}")
            speker.Speak(q_n)

        elif "news about" in query.lower():
            query = query.replace("news about", "")
            try:
                news_api.fetch_data(query)
                speker.Speak(q_n)
            except Exception as e:
                print(e)

