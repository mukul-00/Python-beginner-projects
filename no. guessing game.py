# no. guessing game
import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num) ## randomize the number **imp
guesses = 0
is_running = True

print("python number guessing game")
print(f"Select an number b/w {lowest_num} to {highest_num}")

while is_running: ## it will keep run again and again
    guess = input("Enter the guess : ")
    if guess.isdigit(): ## it can read whether the input is string or not if its string then the code will pass
        guess = int(guess)  ## we cant put int like this[guess = int(input("Enter the guess: ")] since isdigit() cant detect integer
        guesses += 1
        if guess <lowest_num or guess > highest_num:
            print("That number is out of range")
            print(f"Select an number b/w {lowest_num} to {highest_num}")
        elif guess < answer:
            print("to low!! try again")
        elif guess > answer:
            print("to high!! try again")
        else:
            print(f"CORRECT! the answer was {answer}")
            print(f"Number of guesses: {guesses}")
            is_running = False ## to break the code (to close the while loop)

    else: ## this else is for string if the guess is in string (goes in else) the guess should be in no. only
        print("Invalid")
        print(f" Please Select an number b/w {lowest_num} to {highest_num}")
