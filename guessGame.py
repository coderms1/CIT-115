# guessGame.py

import random

iSecret = random.randint(1, 10)
iGuess = 0
iTries = 0

while iGuess != iSecret:
    iGuess = int(input("Guess a number from 1 to 10: "))
    iTries += 1

    if iGuess < iSecret:
        print("Too low!")
    elif iGuess > iSecret:
        print("Too high!")

print(f"You got it in {iTries} tries!")
