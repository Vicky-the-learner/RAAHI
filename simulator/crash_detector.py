class CrashDetector:

    def detect(self, sensor_data):

        ax = abs(sensor_data["ax"])
        ay = abs(sensor_data["ay"])
        az = abs(sensor_data["az"] - 9.81)

        total_acceleration = ax + ay + az

        if total_acceleration > 15:
            return "CRASH"

        elif total_acceleration > 5:
            return "HARD BRAKE"

        else:
            return "NORMAL"