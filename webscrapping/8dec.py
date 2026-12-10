import requests 

url = "https://quotes.toscrape.com/"

response = requests.get(url)

print(response.text[:200])
print(response.status_code)

from bs4 import BeautifulSoup

