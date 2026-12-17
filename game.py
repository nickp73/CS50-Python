# A guessing game where the user has to guess a number between 1 and 100. The program will give hints if the guess is too high or too low.
import random
import sys

# Generate a random number between 1 and 100
number = random.randint(1, 100)

# Prompt the user for a level number:
while True:
    try:
        level = input("Level: ")
    except EOFError:
        break
    if not level.isdigit():
        continue

    level = int(level)
    if level < 1:
        continue
    break

while True: # Prompt user to take a guess at the random number
    try:
        guess = input("Guess: ")
    except EOFError:
        break
    if not guess.isdigit():
        continue

    guess = int(guess)
    if guess == 0:
        continue

    if guess < number:
        print("Too small!")
    elif guess > number:
        print("Too large!")
    elif guess == number:
        print("Just right!")
        break