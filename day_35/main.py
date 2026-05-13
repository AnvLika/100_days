import requests

parameters =\
    {"appid":"",
    "lat":52.51,
    "lng":13.40,
     }

get_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather",params=parameters )
data = get_data.json()
print(data)