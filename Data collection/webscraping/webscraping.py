from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests
import re
import time


time.sleep(2)

html_text = requests.get('http://flipkart.com/clothing-and-accessories/bottomwear/pr?sid=clo%2Cvua&p%5B%5D=facets.ideal_for%255B%255D%3DMen&param=2765&offer=nb%3Amp%3A0757c88528%2Cnb%3Amp%3A07a6e3d317%2Cnb%3Amp%3A08hcvv3723&ctx=eyJjYXJkQ29udGV4dCI6eyJhdHRyaWJ1dGVzIjp7InRpdGxlIjp7Im11bHRpVmFsdWVkQXR0cmlidXRlIjp7ImtleSI6InRpdGxlIiwiaW5mZXJlbmNlVHlwZSI6IlRJVExFIiwidmFsdWVzIjpbIkplYW5zLCBUcm91c2Vycy4uIl0sInZhbHVlVHlwZSI6Ik1VTFRJX1ZBTFVFRCJ9fX19fQ%3D%3D').text


soup = BeautifulSoup(html_text, 'lxml')
pants = soup.find_all('div' , class_ = 'bLCLBY nr15la')
for pant in pants:
    company = pant.find('div' , class_ = "Fo1I0b").text.replace(' ','')
    discounted_price = pant.find('div' , class_ = "hZ3P6w").text
    pant_name = pant.find('a' , class_ = "atJtCj").text
    actual_price = pant.find('div' , class_ = "kRYCnD")
    percentage = pant.find('div' , class_ = 'HQe8jr')
    link = pant.find('a' , class_ = 'CIaYa1').get('href')

    product_url = urljoin("https://www.flipkart.com", link) if link else "N/A"

    if percentage is not None or  actual_price is not None :
        actual_price = actual_price.text
        percentage = percentage.span.text

    if percentage is not None:
        pattern = re.compile(r"\d")
        match = pattern.findall(percentage)
        discount = int(''.join(match))
        
        if discount >= 60:
            print(f"""
Company name = {company},
Discounted prince = {discounted_price},
Name of the pants = {pant_name},
Actual prince = {actual_price}
Discounted Percent = {percentage}
Product url = {product_url}""")


    









