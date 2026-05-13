class QuizBrain:

    def __init__(self,q_list):
        self.question_number = 0
        self.question_list = q_list
        self.user_score = 0

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Q.{self.question_number} {current_question.text} True or False? (t/f) ")
        self.check_answer(user_answer, current_question.answer)

    def still_has_question(self):
       return  self.question_number < len(self.question_list)

    def check_answer(self, user_ans, correct_ans):
        if user_ans.lower() == correct_ans.lower():
            print("Correct!")
            self.user_score += 1

        else:
            print("Wrong!")
        print(f"The correct answer was {user_ans}")
        print(f"Your score is {self.user_score}/{len(self.question_list)} \n")







