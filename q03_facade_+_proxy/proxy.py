
class CarProxy:
    def __init__(self,car):
        self._car = car

    def display_fuel(self):
        return self._car.display_fuel()

    def display_location(self):
        return self._car.display_location()
