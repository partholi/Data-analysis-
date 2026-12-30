from requests import Request , Session
from requests.exceptions import ConnectionError , Timeout , TooManyRedirects
import json

url = "jttps://sandbox-api.coinmarketcap.com/v1/cryptocurrency/listinga/latest"

parameters = {
    'start' : '1',
    'limit' : '5000',
    'convert' : 'USD'
}
headers = {
    'Accepta' : 'application/jsaon',
    'X-CMC_PRO_API_KEY' : 'f76cd0a6297946a495fdc28c5156b358',
}

session = Session()
session.headers.update(headers)

try:
    response = session.get(url , params = parameters)
    data = json.loads(response.text)
    print(data)
except (ConnectionError , Timeout , TooManyRedirects) as e:
    print(e)