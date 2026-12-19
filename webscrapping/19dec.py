# java scipt  and dynamic  website  : 
"""
selenium : 

1. use  dynamic  website  
2. brower automate 
3. testing  

pip install -U selenium
"""
import  requests
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd

# ex :1 
"""
driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()
time.sleep(5)
# driver.quit()
"""

# ex :2 
"""
driver = webdriver.Chrome()

driver.get("https://selenium.dev/documentation")

elem = driver.find_element(By.ID, "m-documentationwebdriver")
elem.click()
time.sleep(10)
driver.quit() 
"""
