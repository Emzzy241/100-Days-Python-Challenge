from datetime import datetime
import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    
    def __init__(self):
        self._user = os.environ["SHEETY_USERNAME"]
        self._password = os.environ["SHEETY_PASSWORD"]
        self.prices_endpoint = os.environ["SHEETY_PRICES_ENDPOINT"]
        self.users_endpoint = os.environ["SHEETY_USERS_ENDPOINT"]
        self._authorization = HTTPBasicAuth(username=self._user, password=self._password)
        self.destination_data = {}
        
    def get_destination_data(self):
        response = requests.get(url=self.prices_endpoint, auth=self._authorization)
        # print(response)
        # print(getattr(response, "from_cache", False))
        data = response.json()
        # print(data)
        self.destination_data = data["prices"]
        return self.destination_data
    
    # Updated the price in the spreadsheet
    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "prices": {
                "lowestPrice": new_price
            }
        }
        requests.put(url=f"{self.prices_endpoint}/{row_id}", json=new_data, auth=self._authorization)
    
    # Getting customers emails and turning into python list
    def get_customer_emails(self):
        response = requests.get(url=self.users_endpoint, auth=self._authorization)
        print(response)
        data = response.json()
        print(data)
        customer_emails_list = []
        # for user in data["users"]:
        #     customer_emails_list.append(user["whatIsYourEmail?"])
            
            # or the list comprehension way:
            # [new_item for item in items]
        customer_emails_list = [user["whatIsYourEmail?"] for user in data["users"]]
            # [cus for user in user["whatIsYourEmail?"]]
        return customer_emails_list
    
    def add_user(self, first_name, last_name, email):
        now = datetime.now()
        timestamp = f"{now.month}/{now.day}/{now.year} {now.hour}:{now:%M:%S}"

        new_user = {
            "user": {
                "timestamp": timestamp,
                "whatIsYourFirstName?": first_name,
                "whatIsYourLastName?": last_name,
                "whatIsYourEmail?": email,
            }
        }
        response = requests.post(url=self.users_endpoint, json=new_user, auth=self._authorization)
        if not response.ok:
            print(f"Signup failed: {response.status_code} {response.text}")
        return response.ok