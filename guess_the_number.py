
 import random

number = random.randint(1, 1000)
print("--------------------------------------------")
print("I have a number between 1 and 1000")
print("Can you guess my number?")

guess = None
while guess != number:
    guess = int(input("Please type your guess: "))
    if guess < number:
        print("Too low")
    elif guess > number:
        print("Too high")
    else:
        print("Excellent! You guessed the number!")
