"""A terminal guessing game. Run with Python 3."""
from random import randint

LIMITS = {"1": 10, "2": 5, "3": 3}


def read_number(prompt):
    while True:
        answer = input(prompt).strip()
        if answer.isascii() and answer.isdecimal() and len(answer) <= 3:
            number = int(answer)
            if 1 <= number <= 100:
                return number
        print("Enter a whole number from 1 to 100.")


def play():
    print("Guess a number from 1 to 100.")
    level = input("1 Easy (10 turns), 2 Medium (5), 3 Hard (3): ").strip()
    while level not in LIMITS:
        level = input("Choose 1, 2 or 3: ").strip()
    target = randint(1, 100)
    limit = LIMITS[level]
    for turn in range(1, limit + 1):
        guess = read_number(f"Guess {turn}/{limit}: ")
        if guess == target:
            print(f"Correct! Guesses used: {turn}.")
            return
        if turn < limit:
            print("Try higher." if guess < target else "Try lower.")
    print(f"Out of guesses. The number was {target}.")


if __name__ == "__main__":
    play()
