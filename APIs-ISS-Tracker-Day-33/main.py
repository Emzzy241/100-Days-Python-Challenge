# Welcome to Day-33, we are gonna be building an ISS Tracker, and learning many more concepts all relating to today's topic which is APIs
# Today's Project goal will be to try and track where the ISS is currently at in the sky, ISS is pretty much short form of International Space Station

# When the ISS in the sky is right above where we are, then we are going to send ourselves an email telling us to look up and spot the fast moving ISS
# An Application Programming Interface, APIs for short is a set of commands, functions, protocols, and objects that programmers can use to create software
# or interact with an external system. Essentially, your API is an interface or a barrier between your program and external systems

# She used the kitchen as data, restaurant as external system, and a hungry person analogy.... The menu serves as an interface between the hungry person and the restaurant
# An API is similar to a menu, it is all of the things that you can do to interact with an external system such as a website that carries data like NBA, Yahoo weather, and much more.

# Now one of the most important aspects of an API is the API endpoint, imagine that as a location. TO get data from an external service, you need to know what location that data is stored
# For example, if you want to get data about orders, in an e-commerce website, you would not be seen going to the /products location to get that data
# Most times, it is always just a url, for example, to get data from a location at coinbase, it would be: api.coinbase.com, this is the location where the coinbase data can be found 
# A bank teller acts as the API, an interface between you and the external system (Bank Vault), you ca make many requests to the bank teller, like asking for some money, which would probably require an ID first, and ensuring you have an account number or sufficient funds
# A simple API: International Space Station Current Location API
# JSON, initially built as a way to transmit data over Javascript alone, but it ended up being the internet standard across several programming languages
# A nice analogy here: Saw a wardrobe at IKEA, and would love to get it, the entire wardrobe cannot fit into your car, so IKEA sells you a flatpack that fits easily into your car.
# This is similar to JSON, it does not have a lot of indentations or spaces, it is just a single line, it just has a couple of symbols to denote which are the keys, which are the values,
# which are the separate key-value pairs, and this can be transported across the internet very quickly because of how small it is, 
# So once you receive this json, you can restructure it back into your python dictionary or javascript object, C# Object, etc... And this is the equivalent
# of taking a screw driver and putting together that IKEA furniture
# Response codes have specific meaning, but the most important thing they tell us is if our request succeeded or failed
# A famous one is: 404, means the thing you're looking for does not exist.
# Summary of response code by looking at their first number
# 1XX: Hold On, Somethings happening. This is not final
# 2XX: Here You Go, everything was successful, and you should be getting the data you expected
# 3XX: Go Away, you don't have permission to get this thing, so go away.... Hmmmnnnn, how about the 302?
# 4XX: You Screwed Up, either it could be a 404, what you seek does not exist
# 5XX: I screwed Up; I as the server screwed up, maybe the server is down or the website is down or something relating to the system

# The requests module is the most popular way for python developers to work with APIs


# Let us demonstrate now
import requests
from datetime import datetime

# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# # if response.status_code != 404:
# #     raise Exception("THat resource does not exist")
# # elif response.status_code == 401:
# #     raise Exception("You are not authorized to access this data")
# # ... For every single status code 

# # As opposed to doing the above, we can do:
# # Response.raise_for_status() will raise an HTTPError if the HTTP request returned an unsuccessful status code.

# response.raise_for_status()

# data = response.json()
# longitude = data["iss_position"]["longitude"]
# latitude = data["iss_position"]["latitude"]

# iss_position = (longitude, latitude)

# print(iss_position)
# print(response.status_code)

# Request Format: {'message': 'success', 'iss_position': {'latitude': '49.9952', 'longitude': '-93.2146'}, 'timestamp': 1795819893}
# To see where the longitude and latitude is, go to: https://www.latlong.net/
# Next Lesson, APIs have API Parameters which allows it to give an input when making your API request,
# so that you can get different pieces of data back, depending on your input
# Not all APIs have parameters, some are just increasingly very very simple to use like the iss api 
# Sunset and sunrise times API, gives the time the sun will set and rise at your location
# This API needs parameters, where you are to be able to respond

# Sunset and Sunrise API

MY_LAT = 8.478600
MY_LONG = 4.536080

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0 # formatted=0  (ISO 8601) follows unix time, always ISO 8601, no parameter needed
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()

data = response.json()
sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]

print(sunrise)
print(sunset)

time_now = datetime.now()

print(time_now.hour)

# Completing the ISS Overhead Notifier Application now