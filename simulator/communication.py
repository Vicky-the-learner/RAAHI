import requests

API_URL = "http://127.0.0.1:8000/incident"


def send_incident(vehicle):

    payload = {
        "vehicle_id": vehicle.vehicle_id,
        "latitude": vehicle.latitude,
        "longitude": vehicle.longitude,
        "speed": vehicle.speed,
        "status": vehicle.driving_state
    }

    try:

        response = requests.post(API_URL, json=payload)

        print("\n========== SERVER RESPONSE ==========")
        print(response.json())
        print("=====================================\n")

    except Exception as e:

        print("Connection Error:", e)