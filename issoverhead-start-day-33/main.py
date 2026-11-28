import requests
from datetime import datetime
import smtplib
import os
from dotenv import load_dotenv
import time

load_dotenv()

MY_LAT = 51.507351
MY_LONG = -0.127758

MY_EMAIL = os.getenv("MY_APP_EMAIL")
MY_PASSWORD = os.getenv("MY_APP_PASSWORD")

print(MY_EMAIL)
print(MY_PASSWORD)


def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    #Your position is within +5 or -5 degrees of the ISS position.
    if MY_LAT-5 <= iss_latitude <= MY_LAT+5 and MY_LONG-5 <= iss_longitude <= MY_LONG+5:
        # if both of these are true, then my position is definitely within + or -5 degrees of the iss position
        return True

    
def is_night():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }
    
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now().hour
    
    if time_now >= sunset or time_now <= sunrise:
        # It's dark
        return True
    
# TO temporarily test code:
# def send_email():
#     with smtplib.SMTP("smtp.gmail.com", 587) as connection:
#         connection.starttls()
#         connection.login(MY_EMAIL, MY_PASSWORD)
#         connection.sendmail(
#             from_addr=MY_EMAIL,
#             to_addrs=MY_EMAIL,
#             msg="Subject: Look up ☝️\n\nThe ISS is above you in the sky.".encode("utf-8")
#         )

while True:   
    time.sleep(60) # running our script only after every 60 seconds
    if is_iss_overhead() and is_night():
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(MY_EMAIL, MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=MY_EMAIL,
                msg="Subject: Look up ☝️\n\nThe ISS is above you in the sky."
            )
    # Temporarily testing code:
    # send_email()
    # print("Test email sent successfully")
        


#If the ISS is close to my current position
# and it is currently dark. DONE

# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.



# Monitor your mailbox, and run this code for 24 hours to see how it goes.
