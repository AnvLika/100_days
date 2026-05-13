import requests


question_data_api = requests.get("https://opentdb.com/api.php?amount=10&category=18&type=boolean")
question_data_json = question_data_api.json()
question_data = question_data_json["results"]
