import random

number = random.randint(1, 50)
attempts = 7

while attempts > 0:
    guess = int(input("Enter your guess: "))
    
    if guess == number:
        print("Correct!")
        break
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")
    
    attempts -= 1

if attempts == 0:
    print("Better luck next time!")