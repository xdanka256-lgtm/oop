from abc import ABC, abstractmethod

class Workout(ABC):
    @abstractmethod
    def exercise(self):
        pass
    def change_clothes(self):
        print("Changing into workout clothes")

    def drink_water(self):
        print("Drinking water")

    def take_shower(self):
        print("Taking shower")
    def workout(self):
        self.change_clothes()
        self.drink_water()
        self.exercise()
        self.take_shower()
class ChestWorkout(Workout):
    def exercise(self):
        print("Performing bench press")
        print("Performing fly machine")
        print("Performing push ups")
class BackWorkout(Workout):
    def exercise(self):
        print("Performing pull ups")
        print("Performing deadlift")
class LegsWorkout(Workout):
    def exercise(self):
        print("Performing leg press")
        print("Performing squats")
class BicepsWorkout(Workout):
    def exercise(self):
        print("Performing free lifting weight exercise for biceps")
        print("Performing machine for biceps")
class ShoulderWorkout(Workout):
    def exercise(self):
        print("Performing shoulder press")
        print("Performing machine for back shoulders")
class TricepsWorkout(Workout):
    def exercise(self):
        print("Performing french press")
        print("Performing machine for triceps")