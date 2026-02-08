import random

secret = random.randint(1, 100)
count = 0
guess = 0

print("I am thinking of a number between 1 and 100.")

while guess != secret:
    
    guess = int(input("What is your guess? "))
    count = count + 1
    
    if guess < secret:
        print("Too low, try a higher number.")
    elif guess > secret:
        print("Too high, try a lower number.")
    else:
        print("Correct! You win!")
        print("It took you " + str(count) + " guesses.")

print("Game over!")
