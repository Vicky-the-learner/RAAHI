import random

class GPSSimulator:

    def update_location(self, latitude, longitude, speed):

        # Small movement proportional to speed
        delta = speed * 0.000001

        latitude += delta + random.uniform(-0.000002, 0.000002)
        longitude += delta + random.uniform(-0.000002, 0.000002)

        return latitude, longitude