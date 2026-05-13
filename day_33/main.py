import requests
import datetime
import smtplib
import time

LNG = 13.471356724242868
LAT = 52.556345941634135

# LNG = 139.0535
# LAT = 38.1922


parameters = {
    "lat" : LAT,
    "lng" : LNG,
    "formatted": 0,
}

def send_email():
    my_email = "dn240686nas@gmail.com"; password = "hvfptpcdolibwfbo"

    with  smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        message = "The iss station is close and could be visible"
        connection.sendmail(from_addr=my_email,to_addrs="dn240686nas@gmail.com", msg= message)

def check_iss_close():
    response_iss = requests.get(url="http://api.open-notify.org/iss-now.json")
    response_iss.raise_for_status()
    data_iss = response_iss.json()

    lng_iss = float(data_iss['iss_position']['longitude'])
    lat_iss = float(data_iss['iss_position']['latitude'])
    if LNG-5 <= lng_iss <= LNG+5  and LAT-5 <= lat_iss <= LAT+5:
        return True
    else:
        return False

def is_night():
    time = datetime.datetime.now()
    hour = time.hour

    response_sun = requests.get(url="https://api.sunrise-sunset.org/json", params=parameters)
    response_sun.raise_for_status()

    sunrise = response_sun.json()["results"]["sunrise"].split("T")[1].split(":")[0]
    sunset = response_sun.json()["results"]["sunset"].split("T")[1].split(":")[0]
    time_sunrise = int(sunrise) + 2
    time_sunset = int(sunset) + 2
    if time_sunrise >= hour or  hour >= time_sunset:
        return True
    else:
        return False

def can_i_see_iss():
    print("can_i_see_iss")
    if is_night() and check_iss_close():
        send_email()

while True:
    can_i_see_iss()
    time.sleep(60) # Wait for 60 seconds


