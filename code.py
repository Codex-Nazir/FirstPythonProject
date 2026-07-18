# The number guessing game is a simple game where the player has to guess a randomly generated number within a certain range. The player has a limited number of attempts to guess the correct number. After each guess, the game provides feedback on whether the guess was too high, too low, or correct.
import random

print("Hi!, welcome to the Number guessing Game.\n You have 7 chances to guess the number. Let's start! ")
low = int(input("Enter the Lower Bound: "))
high = int(input("Enter the Upper Bound: "))

print(f"\nYou have to guess a number between {low} and {high}. Let's Start the game!")

num = random.randint(low, high)

#Total number of chances
chances = 7

#Guess Counter
guess_count = 0

while guess_count < chances:
    guess_count += 1
    guess = int(input('Enter your guess: '))

    if guess == num:
        print(f"Correct! the number is {num}. you guessed it in {guess_count} attempts.")
        break

    elif guess_count == chances and guess != num:
        print(f'Sorry! The number was {num}. Better Luck Next Time!')
    
    elif guess > num:
        print(f'Too high! Try a lower number.')
    elif guess < num:
        print(f'Too low! Try a higher number.')
