from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = ("Courier", "bold")
WORK_MIN = 0.1
SHORT_BREAK_MIN =  0.1
LONG_BREAK_MIN =  0.1

CANVAS_WIDTH = 300
CANVAS_HEIGHT = 250

center_x = CANVAS_WIDTH / 2
center_y = CANVAS_HEIGHT / 2
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    window.after_cancel(timer)
    name_of_app.config(text="Timer" ,fg = GREEN)
    canvas.itemconfig(timer_text, text= "00:00")
    global reps
    reps = 0

# ---------------------------TIMER MECHANISM ----------------------------- #
def start_timer():
    global reps
    reps += 1
    if reps % 8 == 0:
        name_of_app.config(text="Long break")
        check_box.config(text="✔")
        countdown_(LONG_BREAK_MIN * 60)
    elif reps % 2 == 0:
            countdown_(SHORT_BREAK_MIN * 60)
            name_of_app.config(text="Short break", fg= RED)
    else:
        countdown_(WORK_MIN * 60)
        name_of_app.config(text="Focus time")

# ------------------------- COUNTDOWN MECHANISM -------------------------- #
def countdown_(count):
    global timer
    count_m = math.floor(count/60)
    count_s = count % 60
    if count_s < 10:
        count_s = f"0{count_s}"
    if count_m < 10:
        count_m = f"0{count_m}"
    canvas.itemconfig(timer_text, text=f"{count_m}:{count_s}")
    if count > 0:
        timer = window.after(1000, countdown_,count -1)
    else:
        start_timer()

# ----------------------------- UI SETUP --------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

'''CANVAS >  img + text'''
canvas = Canvas(width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(center_x, center_y, image=tomato_img)
timer_text = canvas.create_text(center_x, center_y+30, text="00:00", font=(FONT_NAME[0], 20, FONT_NAME[1]))
canvas.grid(row=1, column=1)

'''NAME'''
name_of_app = Label(text="Timer",font=(FONT_NAME[0], 40),highlightthickness=0,fg=GREEN,bg=YELLOW)
name_of_app.grid(column=1, row=0)

'''BUTTONS'''
start_btn = Button(text="Start", command=start_timer,highlightthickness=0,padx=2,pady=2,borderwidth=1, justify="center")
start_btn.grid(row=2, column=0)

reset_btn = Button(text="Reset", command=reset_timer,highlightthickness=0,padx=2,pady=3,borderwidth=1)
reset_btn.grid(row=2, column=2)

check_box = Label(font=(FONT_NAME[0], 40),highlightthickness=0,fg=GREEN,bg=YELLOW)
check_box.grid(row=3, column=1)

window.mainloop()