from abc import ABC, abstractmethod

class State(ABC):
    @abstractmethod
    def handle(self, game):
        pass

class NewGame(State):
    def handle(self, game):
        print("Have a lot of fun in the new RUN")
        game.state = NormalState()

class NormalState(State):
    def handle(self, game):
        if game.health <= 0:
            game.state = DefeatState()
        elif game.levels_completed >= 3:
            game.state = WinState()
        elif game.health <= 20:
            game.state = CriticalState()

class DefeatState(State):
    def handle(self, game):
        print("You have Lost ♥")


class CriticalState(State):
    def handle(self, game):
        if game.health <= 0:
            game.state = DefeatState()

        elif game.levels_completed >= 3:
            game.state = WinState()

        else:
            print("SHIP IS IN THE CRITICAL STATE")

class WinState(State):
    def handle(self, game):
        print("YOU WON!!!")

