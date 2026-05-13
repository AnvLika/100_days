# smtplib.SMTP("smtp.gmail.com", port=587)
# SMTP Standard mail transport protocol


import random
import smtplib
import datetime as dt
my_email = "dn240686nas@gmail.com"
password = "hvfptpcdolibwfbo"

def send_email():
    my_email = "dn240686nas@gmail.com"
    password = "hvfptpcdolibwfbo"

    with open("Birthday Wisher (Day 32) start/quotes.txt", "r") as file:
        file = file.readlines()
        quote_for_today = file[random.randint(0, len(file) - 1)]

    with  smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)

        connection.sendmail(from_addr=my_email,
                            to_addrs="alla.dnipro@gmail.com",
                            msg=f"Subject:Hello\n\n{quote_for_today}")
    connection.close()

today = dt.datetime.today()
day_of_the_week = today.weekday()
print(day_of_the_week)

if day_of_the_week == 1:
    send_email()
