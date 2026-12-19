# Today we will be learning about Advanced Authentication and POST/PUT/DELETE Requests using the header 
# We will also end up building a habit tracker.... Simone Giertz.... A Habit Tracker. Go to it everyday and just tap on it everyday.
# We will be using the Pixela API to build something similar to that.... Pixela allows you to track your habit, also shows your intensity, similar to github streaks (green dots)
# You can pick any habit you want... Dr. Angela's own is cycling.... Some can be how long spending Learning how to code. A tool to help you achieve your goals by the end of today


# HTTP Requests
# GET To get pieces of data.... requests.get(PARAMETERS_INSIDE_HERE)
# POST To Create pieces of data.... requests.post()
# PUT: To Update pieces of data but it Acts like POST... requests.put()
# DELETE: To delete pieces of data... requests.delete()


# Get, we collect information from an external system.... POST, we send pieces of information into an external system, and all we care about here is the response, whether it was successful or not.
# Google Sheets API, Twitter API to post a tweet, etc., Delete to, is to delete pieces of data from an external system


# pixe.la

import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()


MY_TOKEN = os.getenv("TOKEN")
MY_USERNAME = os.getenv("PIXELA_USERNAME")
MY_GRAPH_ID = os.getenv("GRAPH_ID")
pixela_endpoint = os.getenv("PIXELA_ENDPOINT")

# Kindly visit: https://pixe.la/ on steps for creating your own username, token, graph id
# and visit https://docs.pixe.la/ on how to carry out http requests (get, post, put, delete) on pixela

user_params = {
    "token": MY_TOKEN,
    "MY_username": MY_USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}
# token: [required] A token string used to authenticate as a user to be created. The token string is hashed and saved.

# response = requests.post(url=pixela_endpoint, json=user_params)

# print(response.text)

# New Account created successfully:
# $ python main.py
# {"message":"Success. Let's visit https://pixe.la/@dynasty , it is your profile page!","isSuccess":true}

# Step-1: Setting up a user account on pixela
# Step-2: Create a graph definition

# unit: If one was cycling, you keep track in kilometers.... If coding, keep track in minutes or hours, and data type of unit of measure... If reading (whole number = no of pages)

# graph_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs"

# graph_config = {
#     "id": MY_GRAPH_ID,
#     "name": "Dynasty's Coding Graph",
#     "unit": "Minutes",
#     "type": "float",
#     "color": "ajisai"
    
# }
# headers = {
#     "X-USER-TOKEN": TOKEN
# }

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

# Challenge: Adding Data to our graph now

pixel_creation_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}"

today = datetime.now()
# today = datetime.now()
# print(today.strftime("%Y%m%d"))

headers = {
    "X-USER-TOKEN": MY_TOKEN
}

# pixel_data = {
#     "date": today.strftime("%Y%m%d"),
#     "quantity": input("How many minutes did you code today (hint: 60 minutes = 1hr, I also accept floats for minutes)")
# }

# response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
# print(response)


dynasty_input = input("How many minutes did you code today? (Answer in float please, e.g; 125.00): ")

pixel_update_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}/{today.strftime('%Y%m%d')}"
pixel_update_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": dynasty_input
}

response = requests.put(url=pixel_update_endpoint, json=pixel_update_data, headers=headers)
print(response.text)

# The delete method. 

# To Delete one of the pixels in our graph.... I would delete the previous days own, since I most likely did not code yester, 15th december 2026
# And might even also add Monday's own too

# yesterday = "20261215"
# pixel_delete_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}/{yesterday}"

# response = requests.delete(url=pixel_delete_endpoint, headers=headers)
# print(response.text)