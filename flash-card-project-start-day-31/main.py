from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}

try:
    data = pandas.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("./data/french_words.csv")
    print(original_data)
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")
    

# print(to_learn)

def next_card():
    # takes the words from the csv, and get hold of some of these words and their translations
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    # print(current_card["French"])
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    canvas.itemconfig(card_background, image=card_front_img)
    flip_timer = window.after(3000, func=flip_card)
    
def flip_card():
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fil="white")
    canvas.itemconfig(card_background, image=card_back_img)
    
def is_known():
    """A function that removes the current card from the cards that are in the list of words to learn."""
    """Remember, the current card is a dictionary that we got by randomly choosing from our list: to_learn... Now if user clicks known button, the current card will be removed from our list to learn."""
    to_learn.remove(current_card)
    print(len(to_learn))
    data = pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv", index=False)
    next_card()

window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, func=flip_card)

canvas = Canvas(width=800, height=526)
card_front_img = PhotoImage(file="./images/card_front.png")
card_back_img = PhotoImage(file="./images/card_back.png")
card_background = canvas.create_image(400, 263, image=card_front_img) # Creating an image that is half the size of our canvas' width and height
card_title = canvas.create_text(400, 150, text="", font=("Arial", 40, "italic")) #... The positions specified for our texts here are relative to the canvas... 400 makes it half way of the width of our canvas, and 150 makes it a little off the top
card_word = canvas.create_text(400, 263, text="", font=("Arial", 60, "bold"))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)
# highlighthickness gets rid of the white line around 

cross_image = PhotoImage(file="./images/wrong.png")
unknown_button = Button(image=cross_image, highlightthickness=0, command=next_card)
unknown_button.grid(row=1, column=0)

check_image = PhotoImage(file="./images/right.png")
known_button = Button(image=check_image, highlightthickness=0, command=is_known)
known_button.grid(row=1, column=1)

next_card()

window.mainloop()
# Last Feature was loading up the words we are yet to learn actually..... Essentially Step-4, Saving your progress

"""All Done with the Project now. THis Project can also be used to learn not just French but any programming language out there
    This Project can even be turned into a Programming Fact Learning application, on the front page we have the programming fact, on the back page is the meaning of that fact.
    Oh Boy, what a great Project, Thank you Jesus... Will be modifying the flash card app very soon
"""