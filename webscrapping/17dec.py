import pandas as pd 
import requests 
from bs4 import BeautifulSoup
import time 
# pagnition  :  one  or  more than  page  scrape   

base_url ="https://books.toscrape.com/catalogue/page-{}.html"

data =[] 

for i in range(4) :
    url = base_url.format(i+1)
    res = requests.get(url)
    soup = BeautifulSoup(res.text,"html.parser")

    books =soup.find_all("article",class_="product_pod")

    for i in books:
        book_name = i.find("h3").a["title"]
        price = i.find("p",class_="price_color").text
        instock = i.find("p",class_="instock").text.strip()

        data.append({
            "book_name":book_name,
            "price":price,
            "instock":instock
        })
    print(f"page {i} is completed")
    time.sleep(1)

df=pd.DataFrame(data) 
df.to_csv("books.csv",index=False)

