import json
import win32com.client
import requests
import time

speker = win32com.client.Dispatch('SAPI.SpVoice')

def fetch_data(query):
       url = (f'https://newsapi.org/v2/everything?q={query}&'
              'apiKey=aa9a284575b5449eb42bbee20265c551')

       response = requests.get(url)

       data = response.json()
       speker.Speak('top news article')
       for i, article in enumerate(data['articles']):
              if i == 10:
                  break
              title = article['title']
              url = article['url']
              title_str = json.dumps(title, indent=4)
              url_string = json.dumps(url, indent=4)
              print(f"Article {i + 1}: {title_str} || {url_string}")
              # speker.Speak(f"Article {i + 1}: {title_str}")
              # time.sleep(0.1)