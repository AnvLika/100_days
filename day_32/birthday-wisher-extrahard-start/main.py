import pandas as pd
import smtplib
import random
import datetime as dt

# ______Send email
def send_email(receiver_email, letter):
    my_email = "dn240686nas@gmail.com"; password = "hvfptpcdolibwfbo"

    with  smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        message = f"Subject:Happy Birthday!\n\n{letter}".encode("utf-8") #<<new
        connection.sendmail(from_addr=my_email,to_addrs=receiver_email,msg=message)

# ______ Check if today matches a birthday
today = dt.datetime.today()
today_tuple = (today.month, today.day) #<<new   # today_date = f"{today.day}.{today.month}"  << my

# ______ Get info with all birthdays
try:
    df = pd.read_csv("birthdays.csv")
except FileNotFoundError:
    print("Error: birthdays.csv not found.")

else:
    birthdays =  df.to_dict(orient="records")
    for birthday in birthdays:
        person_birthday = (int(birthday["month"]), int(birthday["day"])) #<<new #bd=f"{int(birthday['day'])}.{int(birthday['month'])}" << my

        if today_tuple == person_birthday:

            letter_to_open = f"letter_templates/letter_{random.randint(1, 4)}.txt"
            with open(letter_to_open, "r") as file:
                letter_template = file.read()

            name = f"{birthday['name']}"
            letter =  letter_template.replace("[NAME]",birthday["name"])
            send_email(birthday["email"], letter)
            print(f"Birthday email sent to {birthday['name']}!")