#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

# from data_manager import sheet_data
import requests_cache
from pprint import pprint
import calendar
from data_manager import DataManager
from datetime import datetime, timedelta, date
import os
from flight_search import FlightSearch
from notification_manager import NotificationManager
from flight_data import find_cheapest_flight
from dotenv import load_dotenv
load_dotenv()

SHEETY_USERNAME = os.getenv("SHEETY_USERNAME")
SHEETY_PASSWORD = os.getenv("SHEETY_PASSWORD")

# today = datetime.today()
# tomorrow = today + timedelta(days=1)
# six_month_from_today = timedelta(days=120)
# print(tomorrow)
# print(six_month_from_today)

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

sheet_data = data_manager.get_destination_data()
# print(sheet_data)
pprint(sheet_data)

customer_emails = data_manager.get_customer_emails()
pprint(customer_emails)

# ---------------Set the dates---------
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6*30))

flight_search = FlightSearch()

# ---------------- Search all the destinations ------------
# Set your origin airport (London Heathrow)

ORIGIN_CITY_IATA = "LHR"

notification_manager = NotificationManager()

for destination in sheet_data:
    pprint(f"Getting flights for {destination['city']}...")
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
        print(f"No direct flight to {destination['city']}. Looking for indirect flights...")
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
        pprint(f"Lower price flight found to {destination['city']}!")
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
# for destination in sheet_data:
#     pprint(f"Getting flights for {destination['city']}...")
#     flights = flight_search.check_flights(ORIGIN_CITY_IATA, destination["iataCode"], from_time=tomorrow, to_time=six_month_from_today)

#     # flights = flight_search.check_flights(
#     #     origin_city_code="LHR",
#     #     destination_city_code="CDG",
#     #     from_time=tomorrow,
#     #     to_time=six_month_from_today
#     # )

#     # print(flights)
#     # pprint(flights)

#     # Initializing notification manager class

#     # --------- Show the cheapest flight -----------
#     cheapest_flight = find_cheapest_flight(flights, return_date=six_month_from_today.strftime("%Y-%m-%d"))
#     pprint(f"{sheet_data[0]['city']}: GBP {cheapest_flight.price}")

#     if cheapest_flight.price != "N/A" and cheapest_flight.price < sheet_data[0]["lowestPrice"]:
#         pprint(f"Lower price flight found to {sheet_data[0]['city']}!")
#         data_manager.update_lowest_price(sheet_data[0]["id"], cheapest_flight.price)
#         notification_manager.send_email_notification(
#                         message_body=f"Low price alert! Only GBP {cheapest_flight.price} to fly "
#                                     f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
#                                     f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
#         )
# # PrettyPrinter()

# data_manager = DataManager()

# # savePP = pprint(data_manager.sheet_data)

# pprint.pp(data_manager.sheet_data)

# pprint.pprint(data_manager.sheet_data)

# lasses
# PrettyPrinter()
#     Handle pretty-printing operations onto a stream using a configured
#     set of formatting parameters.

# Functions
# pformat()
#     Format a Python object into a pretty-printed representation.

# pprint()
#     Pretty-print a Python object to a stream [default is sys.stdout].

# saferepr()
#     Generate a 'standard' repr()-like value, but protect against recursive
#     data structures.