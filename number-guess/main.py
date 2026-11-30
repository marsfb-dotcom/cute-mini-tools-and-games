"""Number Guessing Game"""
import random
def play(guess: int, target: int) -> str:
    return "Bingo!" if guess==target else ("Too high" if guess>target else "Too low")
if __name__=="__main__":
    t=random.randint(1,100); print("Guess a number 1-100, e.g. play(50, target)"); print(play(50,t), "| target was", t)
