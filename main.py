import random

class Game:
    def __init__(self):
        self.number = random.randint(1,100)
        self.lives = 6
        self.attempts = 0

    def guess (self):
        if self.lives != 1:
            print(f"You have {self.lives} lives")
        else:
            print(f"You have {self.lives} live")

        answer = int(input("Enter a number: "))
        self.lives -= 1
        self.attempts += 1


        if answer > self.number:
            print("Too high")
        elif answer < self.number:
            print("Too low")
        elif answer == self.number:
            return(f"You won! You found the number in {self.attempts} attempts")
        
        if self.lives == 0:
            print(f"You lost! The number I was thinking of was {self.number}.")
            return True
        return False
    
game = Game()

while game.guess() is not True:
    pass