import  requests 
from bs4 import BeautifulSoup
import pandas as pd

"""
Beautiful Soup is a popular Python library used for parsing HTML and XML documents to extract data, making it a staple tool for web scraping. It converts raw, sometimes messy markup into a navigable parse tree

What is html.parser in Python?
Definition: html.parser is Python's built-in HTML parser that reads and understands HTML code and converts it into a structure that Python can navigate.

In simple words, it helps BeautifulSoup understand the HTML structure of a website.
Why do we use it?
When we fetch a webpage using Requests, we receive HTML content.

BeautifulSoup needs a parser to understand that HTML content.


"""

url = "https://quotes.toscrape.com/"

response = requests.get(url)
# print(response.text)  # HTML  code 

soup = BeautifulSoup(response.text, "html.parser") 
quotes =soup.find_all("div",class_="quote")
data =[]
for  i in quotes :
    quotes_text = i.find("span",class_="text").text
    author_text = i.find("small",class_="author").text

    data.append({"quote":quotes_text,
                 "author":author_text})

#cvs file : 
df = pd.DataFrame(data)
df.to_csv("quotes.csv",index=False)

