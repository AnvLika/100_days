# new_d = {new_key:new_val for (key, value) in dict.items() if test}

import pandas
names = ["Alex", "Beth", "Caroline", "Dave", "Eleonor", "Freddie"]
scores  = [2,3,5,6,5,4]

students_scores = {student: score for student, score in zip(names, scores)}
print(students_scores)


passed_students = {student: score for (student, score) in students_scores.items() if score > 3}
print(passed_students)

students = {
    "names" : ["Alex", "Beth", "Caroline", "Dave", "Eleonor", "Freddie"],
    "scores" :[2,3,5,6,5,4]
}

'''loop trough dataframe'''

student_df = pandas.DataFrame(students)
print("here is the student data frame: \n",student_df)

for index,row in student_df.iterrows():
    print("here is the data", index, row)
