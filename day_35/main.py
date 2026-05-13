import requests

parameters =\
    {"appid":"df7936e9b696d22b7e4d8fbf076d91ae",
    "lat":52.51,
    "lng":13.40,
     }

get_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather",params=parameters )
data = get_data.json()
print(data)