# # import smtplib

# # my_email = "dynasty.dev241@gmail.com"
# # password = "dsuydehdiyfyjjhy"  # Gmail App Password (no spaces)

# # # Option A: Explicit TLS on port 587
# # with smtplib.SMTP("smtp.gmail.com", port=587, timeout=15) as connection:
# #     connection.starttls()
# #     connection.login(user=my_email, password=password)
# #     connection.sendmail(
# #         from_addr=my_email,
# #         to_addrs="mjemmanuel241@gmail.com",
# #         msg="Subject:Hello\n\nHello",
# #     ) 

# import smtplib 

# my_email = "dynasty.dev241@gmail.com"
# password = "dsuydehdiyfyjjhy"

# with smtplib.SMTP("smtp.gmail.com", port=587) as connection:    
#     connection.starttls()
#     connection.login(user=my_email, password=password)
#     connection.sendmail(
#         from_addr=my_email, 
#         to_addrs="mjemmanuel241@gmail.com", 
#         msg="Subject:Hello222\n\nThis is the body of my email.")

# # Run the 2FA Parole and do vice versa, swapping out sender and recipient
# # import smtplib 

# # my_email = "mjemmanuel241@gmail.com"
# # password = "dsuydehdiyfyjjhy"

# # with smtplib.SMTP("smtp.gmail.com", port=587) as connection:    
# #     connection.starttls()
# #     connection.login(user=my_email, password=password)
# #     connection.sendmail(
# #         from_addr=my_email, 
# #         to_addrs="dynasty.dev241@gmail.com", 
# #         msg="Subject:Hello222\n\nThis is the body of my email.")
#     # connection.close().... Now with the with keyword, once it is done with sending the email, it will close up the connection immediately.
    


# import datetime as dt

# now = dt.datetime.now() # 2026-11-26 21:32:03.713517
# year = now.year
# # month = now.month, hour , minute, millisecond, etc
# month = now.month
# day_of_week = now.weekday()
# print(day_of_week) # computer starts counting from 0. 1=monday, 4=friday, 3=thursday
# if year == 2020:
#     print("Wear a face mask")
# # print(type(year)) # <class 'int'>
# # print(type(now)) # <class 'datetime.datetime'>

# date_of_birth = dt.datetime(year= 1995, month= 12, day=15, hour=4)
# print(date_of_birth)

# Creating a monday motivational quote

import datetime as dt
import smtplib
import random
import os
from dotenv import load_dotenv

load_dotenv()

my_email = os.getenv("MY_APP_EMAIL")
password = os.getenv("MY_APP_PASSWORD")


now = dt.datetime.now()
day_of_week = now.weekday()

if day_of_week == 4:
    with open("quotes.txt") as quotes:
        # contents = quotes.read()
        # quotes_list = contents.split("\n")
        # Alternative way of doing things:
        all_quotes = quotes.readlines()
        todays_quote = random.choice(all_quotes)
        # print(todays_quote)
    # You will still be able to have access to the todays_quote variable nested inside the with open for our file
    # Outside the with block, we can still access our code
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:    
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email, 
            to_addrs=my_email, 
            # to_addrs="mjemmanuel241@gmail.com", 
            msg=f"Subject:FRIDAY'S MOTIVATION + KEEP GOING + Great Quote\n\nHi there, today's quote is: {todays_quote}")
            
            # All done by myself, and I had to research that .split() method though to convert quotes file content into a list
            # You did excellently well, my Chief sir.... Salute 👌