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


# # pixe.la

# import requests
# from datetime import datetime, timedelta, date
# import os
# from dotenv import load_dotenv

# load_dotenv()


# MY_TOKEN = os.getenv("TOKEN")
# MY_USERNAME = os.getenv("PIXELA_USERNAME")
# MY_GRAPH_ID = os.getenv("GRAPH_ID")
# pixela_endpoint = os.getenv("PIXELA_ENDPOINT")

# # Kindly visit: https://pixe.la/ on steps for creating your own username, token, graph id
# # and visit https://docs.pixe.la/ on how to carry out http requests (get, post, put, delete) on pixela

# user_params = {
#     "token": MY_TOKEN,
#     "MY_username": MY_USERNAME,
#     "agreeTermsOfService": "yes",
#     "notMinor": "yes"
# }
# # token: [required] A token string used to authenticate as a user to be created. The token string is hashed and saved.

# # response = requests.post(url=pixela_endpoint, json=user_params)

# # print(response.text)

# # New Account created successfully:
# # $ python main.py
# # {"message":"Success. Let's visit https://pixe.la/@dynasty , it is your profile page!","isSuccess":true}

# # Step-1: Setting up a user account on pixela
# # Step-2: Create a graph definition

# # unit: If one was cycling, you keep track in kilometers.... If coding, keep track in minutes or hours, and data type of unit of measure... If reading (whole number = no of pages)

# # graph_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs"

# # graph_config = {
# #     "id": MY_GRAPH_ID,
# #     "name": "Dynasty's Coding Graph",
# #     "unit": "Minutes",
# #     "type": "float",
# #     "color": "ajisai"
    
# # }
# # headers = {
# #     "X-USER-TOKEN": TOKEN
# # }

# # response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# # print(response.text)

# # Challenge: Adding Data to our graph now

# pixel_creation_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}"

# today = datetime.now()
# yesterday = today - timedelta(days=1)
# print(yesterday)
# # today = datetime.now()
# # print(today.strftime("%Y%m%d"))

# headers = {
#     "X-USER-TOKEN": MY_TOKEN
# }

# # pixel_data = {
# #     "date": today.strftime("%Y%m%d"),
# #     "quantity": input("How many minutes did you code today (hint: 60 minutes = 1hr, I also accept floats for minutes)")
# # }

# # response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
# # print(response)

# print("\n" * 20)
# print("-------------------------Welcome to Dynasty's Personal Habit Tracker--------------------")

# first_input = input("What day are you entering your stat for?: Enter 't' for today, 'y' for yesterday, and 'o' for any other day: ").lower()

# if first_input == "t":
#     dynasty_input = input("How many minutes did you code today? (Answer in float please, e.g; 125.00): ")

#     pixel_update_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}/{today.strftime('%Y%m%d')}"
#     pixel_update_data = {
#         "date": today.strftime("%Y%m%d"),
#         "quantity": dynasty_input
#     }

#     response = requests.put(url=pixel_update_endpoint, json=pixel_update_data, headers=headers)
#     print(response.text)
    
# if first_input == "y":
#     dynasty_input = input("How many minutes did you code yesterday? (Answer in float please, e.g; 125.00): ")
#     pixel_update_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}/{yesterday.strftime('%Y%m%d')}"
#     pixel_update_data = {
#         "date": yesterday.strftime("%Y%m%d"),
#         "quantity": dynasty_input
#     }

#     response = requests.put(url=pixel_update_endpoint, json=pixel_update_data, headers=headers)
#     print(response.text)

# if first_input == "o":
#     # TODO: Collect the day and update the day
#     print("Still in progress")
#     other_date_input = date(int(input("Kindly enter the date in this format: YYYYMMDD")))
#     print(other_date_input)


# A better TUI

# Habit tracker powered by https://pixe.la  (docs: https://docs.pixe.la/)
# Install: pip install requests python-dotenv rich

import os
import time
import webbrowser
from datetime import date, datetime, timedelta

import requests
from dotenv import load_dotenv
from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table

load_dotenv()

TOKEN = os.getenv("TOKEN")
USERNAME = os.getenv("PIXELA_USERNAME")
GRAPH_ID = os.getenv("GRAPH_ID")
ENDPOINT = os.getenv("PIXELA_ENDPOINT", "https://pixe.la/v1/users")

GRAPH_URL = f"{ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}"
HEADERS = {"X-USER-TOKEN": TOKEN}
DATE_FORMAT = "%Y%m%d"
ACCENT = "medium_purple1"

console = Console()


# ---------- API ----------
def call_pixela(method, url, **kwargs):
    """Send a request. Pixela randomly rejects some free-tier calls, so retry those."""
    for _ in range(8):
        try:
            response = requests.request(method, url, headers=HEADERS, timeout=10, **kwargs)
            data = response.json()
        except (requests.RequestException, ValueError):
            return {"isSuccess": False, "message": "Could not reach Pixela. Check your connection."}
        if not data.get("isRejected"):
            return data
        time.sleep(1)
    return {"isSuccess": False, "message": "Pixela is busy. Please try again."}


def save_minutes(day, minutes):
    # PUT creates the pixel if it doesn't exist, or overwrites it if it does
    url = f"{GRAPH_URL}/{day.strftime(DATE_FORMAT)}"
    with console.status(f"[{ACCENT}]Painting your pixel...", spinner="dots"):
        return call_pixela("PUT", url, json={"quantity": f"{minutes:.2f}"})


def fetch_week():
    today = date.today()
    params = {
        "from": (today - timedelta(days=6)).strftime(DATE_FORMAT),
        "to": today.strftime(DATE_FORMAT),
        "withBody": "true",
    }
    with console.status(f"[{ACCENT}]Fetching your week...", spinner="dots"):
        return call_pixela("GET", f"{GRAPH_URL}/pixels", params=params)


# ---------- Input ----------
def ask_other_date():
    """Keep asking until we get a real, non-future date. Blank goes back."""
    while True:
        text = Prompt.ask("Enter the date as [bold]YYYYMMDD[/] (blank to go back)", default="", show_default=False).strip()
        if not text:
            return None
        if len(text) != 8 or not text.isdigit():
            console.print("[red]Use exactly 8 digits, e.g. 20261225.[/]")
            continue
        try:
            day = datetime.strptime(text, DATE_FORMAT).date()
        except ValueError:
            console.print("[red]That date doesn't exist on the calendar.[/]")
            continue
        if day > date.today():
            console.print("[red]That day hasn't happened yet.[/]")
            continue
        return day


def ask_minutes(day):
    while True:
        text = Prompt.ask(f"Minutes coded on [bold]{day:%A, %d %B %Y}[/]").strip()
        try:
            minutes = float(text)
        except ValueError:
            console.print("[red]Numbers only, e.g. 125 or 92.5[/]")
            continue
        if 0 <= minutes <= 1440:
            return minutes
        console.print("[red]A day has between 0 and 1440 minutes.[/]")


# ---------- Screens ----------
def show_header():
    console.clear()
    title = f"[bold {ACCENT}]⬢  DYNASTY'S HABIT TRACKER  ⬢[/]\n[dim]One pixel a day. Keep the chain alive.[/]\n[dim]{date.today():%A, %d %B %Y}[/]"
    console.print(Panel(Align.center(title), box=box.DOUBLE, border_style=ACCENT, padding=(1, 2)))


def show_menu():
    menu = Table(box=box.ROUNDED, show_header=False, border_style=ACCENT, expand=True)
    menu.add_column(justify="center", style="bold", width=5)
    menu.add_column()
    for key, label in [
        ("t", "📝  Log today"),
        ("y", "⏪  Log yesterday"),
        ("o", "📅  Log any other day"),
        ("w", "📊  View the last 7 days"),
        ("g", "🌐  Open my Pixela graph"),
        ("q", "👋  Quit"),
    ]:
        menu.add_row(key, label)
    console.print(menu)


def show_week():
    data = fetch_week()
    if "pixels" not in data:
        console.print(Panel(data.get("message", "Something went wrong."), border_style="red"))
        return

    minutes_by_date = {p["date"]: float(p["quantity"]) for p in data["pixels"]}
    best = max(minutes_by_date.values(), default=0) or 1

    table = Table(title="Your last 7 days", box=box.SIMPLE_HEAVY, expand=True)
    table.add_column("Day")
    table.add_column("Progress")
    table.add_column("Minutes", justify="right")

    total = 0
    for offset in range(6, -1, -1):
        day = date.today() - timedelta(days=offset)
        minutes = minutes_by_date.get(day.strftime(DATE_FORMAT), 0)
        total += minutes
        bar = f"[{ACCENT}]{'█' * max(1, round(minutes / best * 20))}[/]" if minutes else "[dim]·[/]"
        table.add_row(f"{day:%a %d %b}", bar, f"{minutes:g}")

    console.print(table)
    console.print(Align.center(f"[bold]Total:[/] {total / 60:.1f} hours"))


def log_day(day):
    minutes = ask_minutes(day)
    if not Confirm.ask(f"Save [bold]{minutes:g} minutes[/] for {day:%d %b %Y}?", default=True):
        console.print("[yellow]Nothing saved.[/]")
        return
    result = save_minutes(day, minutes)
    if result.get("isSuccess"):
        console.print(Panel(f"✅  Saved! {minutes:g} minutes on {day:%d %b %Y}.", border_style="green"))
    else:
        console.print(Panel(f"❌  {result.get('message')}", border_style="red"))


# ---------- App ----------
def main():
    if not all([TOKEN, USERNAME, GRAPH_ID]):
        console.print("[red]Missing TOKEN, PIXELA_USERNAME or GRAPH_ID in your .env file.[/]")
        return

    while True:
        show_header()
        show_menu()
        choice = Prompt.ask("Choose", choices=["t", "y", "o", "w", "g", "q"], case_sensitive=False)

        if choice == "q":
            console.print(f"[{ACCENT}]See you tomorrow. Keep coding! 🚀[/]")
            break
        elif choice == "t":
            log_day(date.today())
        elif choice == "y":
            log_day(date.today() - timedelta(days=1))
        elif choice == "o":
            day = ask_other_date()
            if day is None:
                continue
            log_day(day)
        elif choice == "w":
            show_week()
        elif choice == "g":
            webbrowser.open(f"{GRAPH_URL}.html")
            console.print(f"Graph: {GRAPH_URL}.html")

        Prompt.ask("\n[dim]Press Enter to return to the menu[/]", default="", show_default=False)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        console.print("\nGoodbye! 👋")





# dynasty_input = input("How many minutes did you code today? (Answer in float please, e.g; 125.00): ")

# pixel_update_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}/{today.strftime('%Y%m%d')}"
# pixel_update_data = {
#     "date": today.strftime("%Y%m%d"),
#     "quantity": dynasty_input
# }

# response = requests.put(url=pixel_update_endpoint, json=pixel_update_data, headers=headers)
# print(response.text)

# The delete method. 

# To Delete one of the pixels in our graph.... I would delete the previous days own, since I most likely did not code yester, 15th december 2026
# And might even also add Monday's own too

# yesterday = "20261215"
# pixel_delete_endpoint = f"{pixela_endpoint}/{MY_USERNAME}/graphs/{MY_GRAPH_ID}/{yesterday}"

# response = requests.delete(url=pixel_delete_endpoint, headers=headers)
# print(response.text)