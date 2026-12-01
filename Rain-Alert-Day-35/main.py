# Building our Rain Alert Application Using APIs that require Authentication, some APIs don't have authentication, the data in those APIS are simple and not very valuable
# Why Do People Charge for APIs, they need money too.
# Picking the OpenWeatherMap as an example. They have access to over 4,000 weather stations across the globe
# Their data scientist will take that data, look at those satellite images and process the data in order to figure out the weather 
# and predict the weather for each city in the world... This is very resource-intensive,
# requires a lot of employees, and also server maintenance and electricity costs
# For all of that hassle, if they are going to provide this data for you, then they need to charge.
# Essentially one can see selling APIs as Selling Data
# If you own some sort of private piece of data that you are constantly or you are actively generating foe example weather data from satellite image sor financial data,
# THen it is reasonable to actually sell those data
# Especially if someone will be relying on it to build a commercial company
# To prevent people from abusing this free tier is use of API Key
# Similar to your account password, its a way for the API provider to track how much you are using their API and to authoriize your access an deny you access when you are going over the limit

# Whenever you start using a new API, the best thing to do is to read the documentation first.

# http statuses are the code that we get when we try to talk to another server. Visit: httpstatuses.com
# api_key=OPEN_WEATHER_MAP_API_KEY


# "api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={API key}"

# # Latitude, Longitude for Ilorin
# lat=8.478600
# long=4.536080


# api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid=OPEN_WEATHER_MAP_API_KEY

import requests

import os
from twilio.rest import Client
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage

load_dotenv()

OPM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"

opm_api_key = os.getenv("OPEN_WEATHER_MAP_API_KEY")

my_email = os.getenv("MY_APP_EMAIL")
my_password = os.getenv("MY_APP_PASSWORD")


email_msg = EmailMessage()
email_msg["Subject"] = "Hey there, it will rain today! ☔"
email_msg["From"] = my_email
email_msg["To"] = "emzzyoluwole@gmail.com"
email_msg.set_content(
    "Hello there, I just wanted to tell you to take an umbrella "
    "while you go out, it will rain today ☔"
)
weather_params = {
    "appid": opm_api_key,
    "lat": 8.478600,
    "lon": 4.536080,
    # jeddah, saudi, a rainy place today, 01/12/2026 10:42AM
    # "lat": 21.4858,
    # "lon": 39.1925,
    # port harcourt
    # "lat": 4.8242,
    # "lon": 7.0336,
    # "lat": 6.4541,
    # "lon": 3.3947,
    # "lat": 51.759048,
    # "lon": 19.458599,
    "cnt": 4
}
# Must follow keys in api docs

response = requests.get(url=OPM_ENDPOINT, params=weather_params)
response.raise_for_status()

weather_data = response.json()

# print(weather_data)
# print(weather_data["list"][2]["weather"][0]["id"])

all_opm_weather = weather_data["list"]

will_rain = False
for hour_data in all_opm_weather:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700: # THe type casting 9nt() isn't really necessary though because the json was actually returned as an integer
        # print(hour_data["weather"])
        # print("Bring an umbrella")
        will_rain = True
if will_rain:
    print("Bring an umbrella.")
    # print(weather["weather"][0]["id"])
    
    try:
        twilio_api_key = os.environ["TWILIO_API_KEY"]
        api_secret = os.environ["TWILIO_API_SECRET"]
        account_sid = os.environ["TWILIO_ACCOUNT_SID"]
        client = Client(twilio_api_key, api_secret, account_sid)
    
        # print(twilio_api_key)
        message = client.messages.create(
            body="sms_two_factor_authentication",
            from_="+17372212163",
            # from_="+15554449999",
            # from_=15558675310
            to="+2349012857304",
        )
        
    
        print(message.status)
    except Exception as e:
        print(f"An error ocurred: {type(e).__name__} - {e}")
        print("\n" * 5)
        print("Twilio Failed, trying SMS right away!!!----")
    finally:
        # with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        #     connection.starttls()
        #     connection.login(user=my_email, password=my_password)
        #     connection.sendmail(
        #         from_addr=my_email,
        #         to_addrs="emzzyoluwole@gmail.com",
        #         msg=f"Subject: Hey there, it will rain today!!!\n\nHello There, I just wanted to tell you to take an umbrella while you go out, it will rain today "
        #     )
        
        with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=my_email, password=my_password)
            connection.send_message(email_msg)
        
    
# Twilio has too many rules ad restrictions, I will just use Email actually


# print(all_opm_weather)
# print(weather_data["cod"])
# print(weather_data)
# print(f"The weather id is: {weather_data["list"][0]["weather"][0]}")
# Understand an API documentation very well, its similar to going to someone's house and you don't understand how anything in their house actually works at all

# The way weather services provide the weater condition is through an ID; Known through the API documentation
# https://openweathermap.org/api/weather-conditions#Weather-Condition-Codes-2, you can check the code in jsonviewer.hu and dissect the code with that link.

# Next Lesson: Instead of printing bring an umbrella, we now send an sms message to notify you to bring an umbrella
# Lesson 272: Sending SMS via the Twilio API 
# Twilio is an API Service that allows us to send text messages or phone calls or have a virtual phone number in any country.

# Download the helper library from https://www.twilio.com/docs/python/install


# Find your Account SID at twilio.com/console
# Provision API Keys at twilio.com/console/runtime/api-keys
# and set the environment variables. See http://twil.io/secure
# For local testing, you can use your Account SID and Auth token
# twilio_api_key = os.environ["TWILIO_API_KEY"]
# api_secret = os.environ["TWILIO_API_SECRET"]
# account_sid = os.environ["TWILIO_ACCOUNT_SID"]
# client = Client(twilio_api_key, api_secret, account_sid)

# # print(twilio_api_key)
# message = client.messages.create(
#     body="It's going to rain today. Remember to bring an umbrella ☔",
#     from_="+15017122661",
#     # from_="+15554449999",
#     # from_=15558675310
#     to="+239012857304",
# )

# print(message.status)

# Lesson 273: Try WhatsApp Instead New rules implemented in 2024 in both US and Canada

# Build a scheduler similar to how python anywhere does it
# Lesson 274: Reasons people use environment files:
# 1. Convenience, to prevent certain variables from changing
# 2. Security, not a good idea like you authentication keys or your api keys to be stored in same location with your code
# Environment variables can also be created inside the python anywhere application
# os.environ.get() or os.getenv()

# In python anywhere, we have the export OWN_API_KEY and export AUTH_API_KEY