import requests
from bs4 import BeautifulSoup
import smtplib
import time
import datetime
import csv
import pandas as pd


def Add_data():
    # Connect to the web site

    url = "https://www.amazon.in/AUSK-Graphic-Printed-T-Shirt-Textured/dp/B0H98Q3HQD/ref=sr_1_10?crid=3B610IQBHXU9&dib=eyJ2IjoiMSJ9.gd8zII-lS7pdD5mSATxMa6zB4RcgZxp_BaS19osUmvUqdAWRoEGxgvZMCsWc_chNvTJC8uvluXmIjID1xjpf7mAPj0TNjBYdaqEit7T7XkhRoTXzTrCB_boeV3PtNWKouuGSMllX3yKZOfqM_LETv1GN_k9RAqIoIWd1KmgGHCCkmknskpCDuygMQF5h6EVK4Ui1qang0Nru2AAo4CHPJ2dBPgjQVTuA97zjMutAC6c-3cAvtL3Yn9cZwdZRu9gx3dHXvx-NJXNfxXpDCulcIPDJS9J6XQAK3fPjLv7Ktw0.2Nl2qgR9etgC7OJY9I-G5qO5URJdO2IMtoItTXcJk3g&dib_tag=se&keywords=t-shirt&qid=1798620572&sprefix=t-shir%2Caps%2C348&sr=8-10&th=1&psc=1"


    # making headers 

    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36",
    "accept" : 'application/vnd.com.amazon.api+json; type="product/v2"; expand="buyingOptions[].delivery(product.delivery/v1)"',
    "accept-encoding" : "gzip, deflate, br, zstd",
    "accept-language" : "en-IN"}


    page = requests.get(url , headers = headers)

    soup1 = BeautifulSoup(page.content , "html.parser")
    soup2 = BeautifulSoup(soup1.prettify() , 'html.parser')

    title = soup2.find( id="productTitle").get_text().strip()
    price = float(soup2.find(class_ = "a-price-whole").get_text().strip())
    today = datetime.date.today()

    header = ['Title' , 'Price' , 'Date']
    data = [title , price , today]
    # Appanding the data to the csv file

    with open('Amazon_scraping_dataSet.csv' , 'a' , newline='' , encoding = "UTF8") as file:
        writer = csv.writer(file)
        writer.writerow(data)


def send_mail():
    with open(r'A:\All python files\webscraping\credential.txt' , 'r' , encoding="utf-8") as file:
        credentials = file.read().split("\n")
        user_email = credentials[0].split(':' )[1]
        user_pass = credentials[1].split(':')[1]

    subject = "The shirt You want is below 400RS! Now is your chance to buy!"
    body = "Rohan , This is the moment you should buy that shirt.(wow what a cool guy rohan is.)"

    msg = f"Subject : {subject}\n\nBody : {body}"


    server = smtplib.SMTP_SSL('smtp.gmail.com' , 597)
    
    server.starttls()
    
    server.login(user_email , user_pass)

    server.sendmail(user_email , user_email , msg)

    print("Email has been sent ")



    


# # Connect to the web site

url = "https://www.amazon.in/AUSK-Graphic-Printed-T-Shirt-Textured/dp/B0H98Q3HQD/ref=sr_1_10?crid=3B610IQBHXU9&dib=eyJ2IjoiMSJ9.gd8zII-lS7pdD5mSATxMa6zB4RcgZxp_BaS19osUmvUqdAWRoEGxgvZMCsWc_chNvTJC8uvluXmIjID1xjpf7mAPj0TNjBYdaqEit7T7XkhRoTXzTrCB_boeV3PtNWKouuGSMllX3yKZOfqM_LETv1GN_k9RAqIoIWd1KmgGHCCkmknskpCDuygMQF5h6EVK4Ui1qang0Nru2AAo4CHPJ2dBPgjQVTuA97zjMutAC6c-3cAvtL3Yn9cZwdZRu9gx3dHXvx-NJXNfxXpDCulcIPDJS9J6XQAK3fPjLv7Ktw0.2Nl2qgR9etgC7OJY9I-G5qO5URJdO2IMtoItTXcJk3g&dib_tag=se&keywords=t-shirt&qid=1798620572&sprefix=t-shir%2Caps%2C348&sr=8-10&th=1&psc=1"


# Makning headers 

headers = {
"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36",
"accept" : 'application/vnd.com.amazon.api+json; type="product/v2"; expand="buyingOptions[].delivery(product.delivery/v1)"',
"accept-encoding" : "gzip, deflate, br, zstd",
"accept-language" : "en-IN"}


page = requests.get(url , headers = headers)

soup1 = BeautifulSoup(page.content , "html.parser")
soup2 = BeautifulSoup(soup1.prettify() , 'html.parser')

title = soup2.find( id="productTitle").get_text().strip()
price = float(soup2.find(class_ = "a-price-whole").get_text().strip())
today = datetime.date.today()


print(today)
print(title)
print(price)


# Making a csv file to store the data

header = ['Title' , 'Price' , 'Date']
data = [title , price , today]


with open('Amazon_scraping_dataSet.csv' , 'w' , newline='' , encoding = "UTF8") as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerow(data)

round = 0
while round < 20:
    Add_data()
    round += 1
    time.sleep(1)
    if price < 400:
        send_mail()




