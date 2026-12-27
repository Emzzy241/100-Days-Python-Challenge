import requests
import requests_cache
from pprint import pprint
import calendar
from data_manager import DataManager
from datetime import datetime, timedelta, date
import os
import ui
from flight_search import FlightSearch
from notification_manager import NotificationManager
from flight_data import find_cheapest_flight
from dotenv import load_dotenv
load_dotenv()

SHEETY_USERNAME = os.getenv("SHEETY_USERNAME")
SHEETY_PASSWORD = os.getenv("SHEETY_PASSWORD")
SHEETY_USERS_ENDPOINT = os.getenv("SHEETY_USERS_ENDPOINT")

# today = datetime.today()
# tomorrow = today + timedelta(days=1)
# six_month_from_today = timedelta(days=120)
# print(tomorrow)
# print(six_month_from_today)


def sign_up(data_manager):
    ui.header("New member")
    email = input("Enter your email: ").strip()
    while email != input("Enter your email again: ").strip():
        ui.error("Emails do not match. Try again.")
        email = input("Enter your email: ").strip()

    first_name = input("Enter your first name: ").strip()
    last_name = input("Enter your last name: ").strip()

    if data_manager.add_user(first_name, last_name, email):
        ui.success("You've been added to the Flight Club!")
    else:
        ui.warning("Signup failed. Deals will go to existing users only.")

# print("------------------------Welcome to Dynasty's Flight Club---------------------")
# user_email = input("Enter your email: ")
# user_email_again = input("Enter your email again: ")

# if user_email != user_email_again:
#     print("Emails supplied do not match")
# else:
#     user_first_name = input("Enter your first name: ")
#     user_last_name = input("Enter your last name: ")
    
#     data_manager = DataManager()
#     if data_manager.add_user(user_first_name, user_last_name, user_email):
#         print("User signed up successfully... User Email has been added to spreadsheet")
        
choice = ui.menu()
def add_months(source_data, months):
    month = source_data.month - 1 + months
    year = source_data.year + month // 12
    month = month % 12 + 1
    day = min(source_data.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)

today = date.today()

# print(today)
# four_months_later = add_months(today, 4)
# print(four_months_later)

# ------- Conserve requests and preserve your free plan -----
requests_cache.install_cache(
    "flight_cache",
    urls_expire_after={
        "*.sheety.co*": requests_cache.DO_NOT_CACHE,
        "*": 3600,
    }   
)

# --------------- Talk to sheety ---------------
data_manager = DataManager()
if choice == "2":
    sign_up(data_manager)

sheet_data = data_manager.get_destination_data()
# print(sheet_data)
# pprint(sheet_data)

customer_emails = data_manager.get_customer_emails()
# pprint(customer_emails)

# ---------------Set the dates---------
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6*30))

flight_search = FlightSearch()

# ---------------- Search all the destinations ------------
# Set your origin airport (London Heathrow)

ORIGIN_CITY_IATA = "LHR"

notification_manager = NotificationManager()

for destination in sheet_data:
    # pprint(f"Getting flights for {destination['city']}...")
    ui.header(destination["city"])    
    flights = flight_search.check_flights(
        ORIGIN_CITY_IATA,
        destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today,
    )
    cheapest_flight = find_cheapest_flight(
        flights, return_date=six_month_from_today.strftime("%Y-%m-%d")
    )
    if cheapest_flight.price == "N/A":
        # print(f"No direct flight to {destination['city']}. Looking for indirect flights...")
        ui.warning("No direct flight. Looking for indirect flights...")

        flights = flight_search.check_flights(
            ORIGIN_CITY_IATA, destination["iataCode"],
            from_time=tomorrow, to_time=six_month_from_today,
            is_direct=False,  # the only difference from the first search
        )
        cheapest_flight = find_cheapest_flight(
            flights, return_date=six_month_from_today.strftime("%Y-%m-%d")
        )
    
    pprint(f"{destination['city']}: GBP {cheapest_flight.price}")   # was sheet_data[0]

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:   # was sheet_data[0]
        # pprint(f"Lower price flight found to {destination['city']}!")
        ui.success(f"Lower price found: GBP {cheapest_flight.price}")   # replaces "Lower price flight found..."
        data_manager.update_lowest_price(destination["id"], cheapest_flight.price)   # was sheet_data[0]
        # notification_manager.send_email_notification(
        #     message_body=(
        #         f"Low price alert! Only GBP {cheapest_flight.price} to fly "
        #         f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
        #         f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
        #     )
        # )
        if cheapest_flight.stops == 0:
            stop_info = "This is a direct flight."
        else:
            stop_info = f"This flight has {cheapest_flight.stops} stop(s)."

        message = (
            f"Low price alert! Only GBP {cheapest_flight.price} to fly "
            f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
            f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}. "
            f"{stop_info}"
        )
        notification_manager.send_email_notification(customer_emails, message)

# What we will build today in part 2

# We will enhance the Flight Club with three new features:

# 1. Search for indirect (stopover) flights when no direct flight is available.

# 2. Pull a customer email list from a second sheet in your Google Sheet.

# 3. Send email notifications to all customers when a cheap flight is found.