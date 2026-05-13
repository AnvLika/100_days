# student_dict = {
#     "student": ["Angela", "James", "Lily"],
#     "score": [56, 76, 98]
# }
#
# #Looping through dictionaries:
# for (key, value) in student_dict.items():
#     #Access key and value
#     pass

import pandas
# student_data_frame = pandas.DataFrame(student_dict)
#
# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     pass
#
# # Keyword Method with iterrows()
# # {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}

dict_nato = pandas.read_csv("nato_phonetic_alphabet.csv")
nato_d = {row.letter : row.code for (index,row) in dict_nato.iterrows()}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
def generate_nato_name():
    name = (input("Input your name: \n")).upper()
    try:
        nato_name = [nato_d[letter] for letter in name]
    except KeyError:
        print(f"Sorry, provide only letters")
        generate_nato_name()
    else:
        print(nato_name)

generate_nato_name()