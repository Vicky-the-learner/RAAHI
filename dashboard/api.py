import requests

API_URL = "http://127.0.0.1:8000/incidents"


def get_incidents():
    response = requests.get(API_URL)
    return response.json()