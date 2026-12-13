import json
import requests
from main import app

host = "http://127.0.0.1:8000"

# send a GET using the URL (root)
url = host+"/"
r = requests.get(url)

print('Status Code:', r.status_code)
print('Result:', r.text)

data = {
    "age": 37,
    "workclass": "Private",
    "fnlgt": 178356,
    "education": "HS-grad",
    "education-num": 10,
    "marital-status": "Married-civ-spouse",
    "occupation": "Prof-specialty",
    "relationship": "Husband",
    "race": "White",
    "sex": "Male",
    "capital-gain": 0,
    "capital-loss": 0,
    "hours-per-week": 40,
    "native-country": "United-States",
}

# send a POST using the data above
url = host+"/data/"
r = requests.post(url, json=data)

print('Status Code:', r.status_code)
print('Result:', r.json()["result"])