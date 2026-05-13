from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class Interface:

    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain

        self.window = Tk()
        self.window.title("Trivia questions")
        self.window.config(padx=20 , pady=20, bg=THEME_COLOR)

        self.label_score = Label(self.window, text="Score: 0", bg=THEME_COLOR, font=("Arial", 15))
        self.label_score.grid(row=0, column=1)


        self.canvas = Canvas(width=300, height=250, bg="white")
        self.text_question = self.canvas.create_text(
            150,
            125,
            text="Questions",
            font=("Arial", 20, "italic"),
            width=280,
            fill=THEME_COLOR
        )
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        true_image = PhotoImage(file="images/true.png")
        self.right_btn = Button(image=true_image, highlightthickness=0, command=self.true_btn)
        self.right_btn.grid(row=2, column=0)

        wrong_image = PhotoImage(file="images/false.png")
        self.wrong_btn = Button(image=wrong_image, highlightthickness=0,command=self.false_btn)
        self.wrong_btn.grid(row=2, column=1)

        self.get_question()

        self.window.mainloop()

    def get_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.label_score .config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.text_question, text=q_text)
        else:
            self.canvas.itemconfig(self.text_question, text="You've reached the end of the quiz.")
            self.true_btn().config(state="disabled")
            self.false_btn().config(state="disabled")

    def true_btn(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_btn(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_question)










