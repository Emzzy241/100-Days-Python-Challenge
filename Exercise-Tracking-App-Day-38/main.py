# Previously, you had to be tracking the workout through pen and paper, now we will track it up with code and also save to google sheets... 
# Project inspiration was from Open AI GPT-3 API (2020 mehn) --Called NLP (Natural Language Processing)
# At end of lesson we will run our code using a python online code editor.... We will get the data to run on google sheets.

# Input: Exercise you did: ran 5k and cycled for 20 minutes.
# Immediately we click return, we see our activities get logged on google sheets... Date & Time added automatically, it understood that one of my activity was running, and it figured out the duration based on the distance. Also worked out number of calories that has been used up.
# You will be using:
# Python DateTime strftime()
# APIs and making POST Requests
# Authorization Headers
# Environment Variables 

# Instructions on how to get started.... Let's gooooooooo!!!!

import os
from dotenv import load_dotenv
from datetime import datetime
import requests
load_dotenv()

# VISIT THE FOLLOWING LINKS TO OBTAIN YOUR OWN NUTRITION APP ID AND KEY:
# https://app.100daysofpython.dev/services/nutrition/docs

# VISIT THE Sheety docs for your own Sheety URL and Choose your own form of authentication out of (Basic or Bearer)

NUTRITION_APP_ID = os.getenv("NUTRITION_APP_ID")
NUTRITION_APP_KEY = os.getenv("NUTRITION_APP_KEY")
NUTRITION_BASE_URL = os.getenv("NUTRITION_BASE_URL")
SHEETY_URL = os.getenv("SHEETY_URL")
SHEETY_BEARER_TOKEN = os.getenv("SHEETY_BEARER_TOKEN")


user_input = input("Tell me which exercises you did: ")

# Optional input for the nutrition api key
# data = {
#   "query": "ran 3 miles",
#   "weight_kg": 70,                  
#   "height_cm": 175,                 
#   "age": 30,                     
#   "gender": "male" 
# }
data = {
    "query": user_input
}

headers = {
    "x-app-id": NUTRITION_APP_ID,
    "x-app-key": NUTRITION_APP_KEY
}

# I used Bearer token for authentication in Sheety instead of the basic authentication
headers_sheety = {
    "Authorization": f"Bearer {SHEETY_BEARER_TOKEN}"
}

response = requests.post(f"{NUTRITION_BASE_URL}/v1/nutrition/natural/exercise", json=data, headers=headers)
result = response.json()

print(result["exercises"][0])

today = datetime.now()

for exercise in result["exercises"]:
    body = {
        "sheet1": {
            "date": today.strftime(f"%d/%m/%Y"),
            "time": today.strftime(f"%H:%M:%S"),
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],
        }
    }

sheety_response = requests.post(SHEETY_URL, json=body, headers=headers_sheety)
print(sheety_response.status_code)
print(sheety_response.text)