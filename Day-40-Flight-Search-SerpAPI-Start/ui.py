import os

os.system("")  # lets Windows terminals show colours

GREEN, YELLOW, RED, CYAN, RESET = "\033[92m", "\033[93m", "\033[91m", "\033[96m", "\033[0m"

def header(title):
    print(f"\n{CYAN}{'=' * 50}\n{title.center(50)}\n{'=' * 50}{RESET}")

def success(text):
    print(f"{GREEN}[OK] {text}{RESET}")

def warning(text):
    print(f"{YELLOW}[!] {text}{RESET}")

def error(text):
    print(f"{RED}[X] {text}{RESET}")

def menu():
    header("Dynasty's Flight Club")
    print("1. Send deals to existing users")
    print("2. Add a new user, then send deals to everyone")
    choice = input("Choose 1 or 2: ").strip()
    while choice not in ("1", "2"):
        error("Please type 1 or 2.")
        choice = input("Choose 1 or 2: ").strip()
    return choice