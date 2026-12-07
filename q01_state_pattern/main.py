from game import Game

game = Game()
game.start_game()

game.take_damage(35)
game.level_up()
game.level_up()
game.level_up()

print("Remaining health:", game.health)
print("Current state:", type(game.state).__name__)

print("-"*50)
game2 = Game()
game2.start_game()

game2.take_damage(35)
game2.level_up()
game2.level_up()
game2.take_damage(15)
game2.level_up()

print("Remaining health:", game2.health)
print("Current state:", type(game2.state).__name__)