
import os
import requests
from dotenv import load_dotenv
import pandas as pd
import time


load_dotenv()


df = pd.DataFrame()

def api_runner():
    global df
    api_key = os.getenv("API_KEY")

    url = "https://pro-api.coinmarketcap.com/v3/cryptocurrency/listings/latest"

    headers = {
        'Accept' : "application/json",
        'X-CMC_PRO_API_KEY' : api_key
    }

    params = {
        "start": 1,
        "limit": 5,
        "convert": "INR"
    }


    response = requests.get(
        url ,
        headers=headers,
        params=params
    )

    data = response.json()

    df = pd.json_normalize(data['data'])

    df['time_Stamp'] = pd.to_datetime('now')

# This is how you append the data to the Data Frame
    # df = pd.concat([df, df2], ignore_index=True)


    if not os.path.isfile(r"A:\All python files\crypto.csv"):
        df.to_csv(r"A:\All python files\crypto.csv" , header = "column_names")
    else :
        df.to_csv(r"A:\All python files\crypto.csv" , mode='a' , header = False)




for i in range(10):
    api_runner()
    print("API Runner sucessfully.")
    time.sleep(10) # Sleep for 10 second

exit()
