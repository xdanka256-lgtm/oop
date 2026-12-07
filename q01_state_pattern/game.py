from states import NewGame,DefeatState,WinState

class Game:
    def __init__(self):
        self.health = 50
        self.levels_completed = 0
        self.state = NewGame()

    def take_damage(self,damage = 10):
        if isinstance(self.state,(DefeatState,WinState)):
            print("Dont be greedy the game is already over")
            return
        
        self.health = max(0,self.health - damage)
        self.state.handle(self)

    def level_up(self):
        if isinstance(self.state,(DefeatState,WinState)):
            print("Dont be greedy the game is already over")
            return

        self.levels_completed += 1
        self.state.handle(self)

    def start_game(self):
        self.state.handle(self)

