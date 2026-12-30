from bs4 import BeautifulSoup
import requests
import time
from fake_useragent import UserAgent


url = "https://www.flipkart.com/clothing-and-accessories/winter-wear/~cs-63f0r16b4e/pr?sid=clo%2Cqvw&collection-tab-name=Jackets%2C+Swearshirts&pageCriteria=default&param=2435&offer=nb%3Amp%3A0757c88528%2Cnb%3Amp%3A078cb28117%2Cnb%3Amp%3A08hcvv3723&ctx=eyJjYXJkQ29udGV4dCI6eyJhdHRyaWJ1dGVzIjp7InRpdGxlIjp7Im11bHRpVmFsdWVkQXR0cmlidXRlIjp7ImtleSI6InRpdGxlIiwiaW5mZXJlbmNlVHlwZSI6IlRJVExFIiwidmFsdWVzIjpbIkphY2tldCwgU3dlYXRzaGlydCJdLCJ2YWx1ZVR5cGUiOiJNVUxUSV9WQUxVRUQifX19fX0%3D"


r = requests.get(
    url,
    proxies={
        "http": "http://uhoaxwog:0jg7ehovbje3@45.38.107.97:6014/",
        "https": "http://uhoaxwog:0jg7ehovbje3@45.38.107.97:6014/"
    }
).text

soup = BeautifulSoup(r , 'lxml')

with open("file.html" , "w" , encoding="utf-8") as f:
    f.write(r)


