
class CarFacade:
    def __init__(self):
        self.fuel = 100
        self.location = 'City - Tel-Aviv,Street - Balfour'

    def start_driving(self):
        print("Starting the car")

    def stop_driving(self):
        print("Stopping the car")

    def accelerate(self):
        print("Car is accelerating")

    def decelerate(self):
        print("Car is decelerating")

    def turn_left(self):
        print("Car is turning left")

    def turn_right(self):
        print("Car is turning right")

    def display_fuel(self):
        return self.fuel

    def display_location(self):
        return self.location
