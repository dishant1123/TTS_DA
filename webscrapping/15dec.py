import  requests  
from bs4 import BeautifulSoup
import pandas as pd

"""
url = "https://quotes.toscrape.com/"

reponse = requests.get(url)
soup = BeautifulSoup(reponse.text, "html.parser")
"""
# print(reponse.text[:200])

# all h1 h2 ..... h6 heading  : 
"""
heading  = soup.find_all(["h1","h2","h3","h4","h5","h6"])
for i in heading:
    print(i.text)
"""
# i want  to  print  love inspirational life humor .....
"""
all_tages = soup.find_all("span", class_="tag-item")
for i in all_tages:
    print(i.text)
"""

# i want  print  all  link in a tag 
"""
links = soup.find_all('a')
for link in links:
    print(link.get('href'))
"""
# specify  link  : 
"""
links = soup.find_all('a')
for link in links:
    if 'life' in link.text.lower():
        print(link.get('href'))
"""

# book to scrape  : 

"""url = "https://books.toscrape.com"

reponse = requests.get(url)
soup = BeautifulSoup(reponse.text, "html.parser")

# find_all : 
books =soup.find_all("article",class_="product_pod")

# print books and  price in csv  : 
books_list = []
price_list=[]
for i in books:
    name =i.h3.a['title'] 
    price =i.find("p",class_="price_color").text

    books_list.append(name)
    price_list.append(price)
    
"""