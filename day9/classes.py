class Player:
    def introduce(name, game):
        print(f"My Names is {name} and I play {game}.")

class PlayersMatches:
    def matches(wins, loss):
        total = wins + loss
        print(f"Total Matches Played: {total}")
        
    def winrate(wins, loss):
        total = wins + loss
        winrate = wins / total * 100
        print(f"Your total winrate is: {winrate:.2f}%")
        
        
Player.introduce("Rjhay", "Honor of kings")
PlayersMatches.matches(10, 5)
PlayersMatches.winrate(10, 5)        