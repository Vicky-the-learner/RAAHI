import time
from communication import send_incident

from vehicle import Vehicle
from scenarios import SCENARIOS

vehicle = Vehicle()

for scenario in SCENARIOS:

    vehicle.move(scenario)

    vehicle.display()

    time.sleep(1)

    if vehicle.driving_state == "CRASH":

        print("\n🚨 Crash Detected")

        send_incident(vehicle)

        print("Incident sent successfully.")

        break