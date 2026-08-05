import random

class SensorSimulator:

    def get_sensor_data(self, speed, scenario="NORMAL"):

        if scenario == "NORMAL":

            ax = random.uniform(-0.3,0.3)
            ay = random.uniform(-0.3,0.3)
            az = 9.81 + random.uniform(-0.2,0.2)

        elif scenario == "HARD_BRAKE":

            ax = random.uniform(-7,-5)
            ay = random.uniform(-1,1)
            az = 9.81

        elif scenario == "CRASH":

            ax = random.uniform(-20,-15)
            ay = random.uniform(10,15)
            az = random.uniform(18,25)

        gx = random.uniform(-2,2)
        gy = random.uniform(-2,2)
        gz = random.uniform(-2,2)

        return {
            "ax":round(ax,2),
            "ay":round(ay,2),
            "az":round(az,2),
            "gx":round(gx,2),
            "gy":round(gy,2),
            "gz":round(gz,2)
        }