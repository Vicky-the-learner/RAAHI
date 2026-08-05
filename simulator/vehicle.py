import random
from gps_simulator import GPSSimulator
from sensor_simulator import SensorSimulator
from crash_detector import CrashDetector

class Vehicle:

    def __init__(self):
        self.gps = GPSSimulator()
        
        self.sensor = SensorSimulator()

        self.sensor_data = {}

        self.vehicle_id = "VH001"

        self.speed = 0

        self.latitude = 11.0168
        self.longitude = 76.9558

        self.status = "STOPPED"
        
        self.detector = CrashDetector()
        
        self.driving_state = "NORMAL"
        

    def move(self, scenario):

        increase = random.randint(5,15)

        self.speed += increase

        if self.speed > 120:
            self.speed = 120

        self.latitude, self.longitude = self.gps.update_location(
            self.latitude,
            self.longitude,
            self.speed
        )

        self.status = "MOVING"
        
        self.sensor_data = self.sensor.get_sensor_data(
            self.speed,
            scenario
        )
        
        if scenario == "NORMAL":

            self.speed += random.randint(5,10)

        elif scenario == "HARD_BRAKE":

            self.speed -= random.randint(20,35)

        elif scenario == "CRASH":

            self.speed = 0

        self.speed = max(0, min(self.speed,120))
        self.driving_state = self.detector.detect(self.sensor_data)

    def display(self):

        print("--------------------------------")
        print("Vehicle ID :", self.vehicle_id)
        print("Speed      :", self.speed, "km/h")
        print("Latitude   :", round(self.latitude,6))
        print("Longitude  :", round(self.longitude,6))
        print("Status     :", self.status)
        print()

        print("Accelerometer")

        print("AX :", self.sensor_data["ax"])
        print("AY :", self.sensor_data["ay"])
        print("AZ :", self.sensor_data["az"])

        print()

        print("Gyroscope")

        print("GX :", self.sensor_data["gx"])
        print("GY :", self.sensor_data["gy"])
        print("GZ :", self.sensor_data["gz"])
        
        print()
        print("Driving State :", self.driving_state)
        print("--------------------------------")