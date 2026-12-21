import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

SHEETY_PRICES_ENDPOINT = "https://api.sheety.co/56e8c810d7db1376891c01bd9f8b1d5c/flightDeals/prices"

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    
    def __init__(self):
        self._user = os.environ["SHEETY_USERNAME"]
        self._password = os.environ["SHEETY_PASSWORD"]
        # print(self._password)
        # print(self._user)
        self._authorization = HTTPBasicAuth(username=self._user, password=self._password)
        self.destination_data = {}
        
    def get_destination_data(self):
        response = requests.get(url=SHEETY_PRICES_ENDPOINT, auth=self._authorization)
        data = response.json()
        print(data)
        self.destination_data = data["prices"]
        return self.destination_data
    
    # Updated the price in the spreadsheet
    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "prices": {
                "lowestPrice": new_price
            }
        }
        requests.put(url=f"{SHEETY_PRICES_ENDPOINT}/{row_id}", json=new_data, auth=self._authorization)
        
#     let url = 'https://api.sheety.co/56e8c810d7db1376891c01bd9f8b1d5c/flightDeals/prices/2';
# let body = {
#   price: {
#     ...
#   }
# }
# fetch(url, {
#   method: 'PUT',
#   body: JSON.stringify(body)
# })
# .then((response) => response.json())
# .then(json => {
#   // Do something with object
#   console.log(json.price);
# });
    #     self.sheet_data = {
    #     "prices": [
    #         {
    #             "city": "Paris",
    #             "iataCode": "CDG",
    #             "lowestPrice": 54,
    #             "id": 2
    #         },
    #         {
    #             "city": "Frankfurt",
    #             "iataCode": "FRA",
    #             "lowestPrice": 12345,
    #             "id": 3
    #         },
    #         {
    #             "city": "Tokyo",
    #             "iataCode": "HND",
    #             "lowestPrice": 485,
    #             "id": 4
    #         }
    #     ]
    # }
    # pass