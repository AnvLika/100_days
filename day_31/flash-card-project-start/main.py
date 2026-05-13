import csv
from tkinter import *
import pandas as pd
import random
from tkinter import messagebox
BACKGROUND_COLOR = "#B1DDC6"
CANVAS_WIDTH = 800; CANVAS_HEIGHT = 526; HALF_CANVAS_WIDTH = CANVAS_WIDTH / 2; HALF_CANVAS_HEIGHT = CANVAS_HEIGHT / 2
# ---------------------------- DATA LOADING ------------------------------- #
try:
    df = pd.read_csv("data/words_to_learn.csv")
    if df.empty:
        raise FileNotFoundError

except (FileNotFoundError, pd.errors.EmptyDataError):
    df = pd.read_csv("data/de_en.csv")
    wordlist = df.to_dict(orient="records")
    with open("data/words_to_learn.csv", "w") as file:
        file.write("German,English\n")
else:
    # Если файл найден, превращаем его в список словарей
    wordlist = df.to_dict(orient="records")

word = {}
flip_timer = None



# ----------------------------  pick the  card   ------------------------------- #
def pick_the_word():
    global word, flip_timer
    window.after_cancel(flip_timer)
    if not wordlist:
        messagebox.showinfo(title="Done!", message="You've learned all the words!")
        return
    word = random.choice(wordlist)
    word_de = word["German"]
    card__.itemconfig(card___word, text=word_de, fill= "black")
    card__.itemconfig(card___title, text="German", fill= "black")
    card__.itemconfig(card__.background,image=card_front_img)
    window.after(3000, func=flip_card)


# ----------------------------  show the translation card   ------------------------------- #
def flip_card():
    word_en = word["English"]
    card__.itemconfig(card___title, text="English", fill = "white")
    card__.itemconfig(card___word, text=word_en, fill = "white")
    card__.itemconfig(card__.background,image=card_back_img)


# ----------------------------------------------------------- #
def is_known():
    """Triggered by the checkmark button."""
    wordlist.remove(word)
    # Save remaining words to words_to_learn.csv
    data = pd.DataFrame(wordlist)
    data.to_csv("data/words_to_learn.csv", index=False)
    pick_the_word()



# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
flip_timer = window.after(3000, func=flip_card)


#________card _ and back
card__ = Canvas(width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg=BACKGROUND_COLOR, highlightthickness=0)
card_back_img = PhotoImage(file="/Users/allakoala/PycharmProjects/start-from-day-16/day_31/flash-card-project-start/images/card_back.png")
card_front_img = PhotoImage(file = "/Users/allakoala/PycharmProjects/start-from-day-16/day_31/flash-card-project-start/images/card_front.png")

card__.background = card__.create_image(400 ,263, image=card_front_img)
card___title = card__.create_text(400 ,150,text="German",font=("Arial", 40),fill="black")
card___word =card__.create_text(400 ,263,font=("Arial", 60, "bold"),fill="black")
card__.grid(row=0, column=0, columnspan=2)

#________buttons
right_img_btn = PhotoImage(file="/Users/allakoala/PycharmProjects/start-from-day-16/day_31/flash-card-project-start/images//right.png")
right_btn = Button(window,image=right_img_btn, highlightbackground=BACKGROUND_COLOR,command=is_known)
right_btn.grid(row=1, column=1)


wrong_img_btn = PhotoImage(file="/Users/allakoala/PycharmProjects/start-from-day-16/day_31/flash-card-project-start/images//wrong.png")
wrong_btn= Button(window,image=wrong_img_btn,  highlightbackground=BACKGROUND_COLOR,command=pick_the_word)
wrong_btn.grid(row=1, column=0)



pick_the_word()

window.mainloop()



