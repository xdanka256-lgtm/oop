from facade import CarFacade
from proxy import CarProxy

car = CarFacade()
proxy = CarProxy(car)

print("Driver access")
car.start_driving()
car.accelerate()
car.decelerate()
car.turn_right()
car.turn_left()
car.stop_driving()

print("Fuel:", car.display_fuel())
print("Location", car.display_location())

print("-" * 30)

print("Passenger access")
print("Fuel:", proxy.display_fuel())
print("Location:", proxy.display_location())
