import random
with open("Birthday Wisher (Day 32) start/quotes.txt", "r") as file:
    file = file.readlines()
    quote_for_today = file[random.randint(0, len(file) - 1)]
    print(file[0])