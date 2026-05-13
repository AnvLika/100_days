import  csv
import pandas as pd
import numpy as np
# with open ("/Users/allakoala/PycharmProjects/start_from_ day-16/day_25/day-25-start/weather_data.csv", "r") as file:
#     data = csv.reader(file)
#     temp = []
#     for row in data:
#         if row[1] != "temp":
#             temp.append(int(row[1]))
#
#     for row in temp:
#         print(row)

# print(data['temp'])

data = pd.read_csv("day-25-start/weather_data.csv")

data_dict = data.to_dict()

temp_list = data["temp"].to_list()

average_temp = sum(temp_list)/len(temp_list)
max_t = max(temp_list)

monday = (data[data.day == "Monday"])
temp_f = monday.temp * (9 / 5) + 32


# print(f"the average temp is {average_temp:.2f} and the max temp is {max_t:.2f}")



'''create a DF from scratch'''

data_dict_students = {
    "students" : ["Jack","Ross"],
    "scores" : [33, 25]
}

data = pd.DataFrame(data_dict_students)
data.to_csv("students.csv", index=False)

