# rock, paper and scissors game
# ✨✨another method at line (34) ✨✨
import random

options = ("rock", "paper", "scissors")
playing = True

while playing:

    player = None
    computer = random.choice(options)  ## for computer to randomize automatically while player chose manually

    while player not in options: ## this loop will keep running until an unless the input is rock, paper, scissors (if the input is gun it will run again asking the input again)
        player = input("Enter the choice (rock, paper, scissors): ")

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("Its a tie!✌️")
    elif player == "rock" and computer == "scissors":
        print("You Win!😎")
    elif player == "paper" and computer == "rock":
        print("You Win!😎")
    elif player == "scissors" and computer == "paper":
        print("You Win!😎")
    else:
        print("You lose!😭")

    if not input("Play again? (y/n): ").lower() == "y": ## agr hamare input nhi khelna to choose n other choose y
        playing = False

print("Thanks for playing 😏")

#----------------------------------------------
# import random
#
# options = ["rock", "paper", "scissors"]
#
# while True:
#     player = input("Enter your choice (rock, paper, scissors): ").lower()
#     if player not in options:
#         print("Invalid choice! Please choose again.\n")
#         continue  # restarts loop if invalid input
#
#     computer = random.choice(options)
#
#     print(f"\nYou chose: {player}")
#     print(f"Computer chose: {computer}")
#
#     if player == computer:
#         print("It's a tie! ✌️")
#     elif (player == "rock" and computer == "scissors") or \
#          (player == "paper" and computer == "rock") or \
#          (player == "scissors" and computer == "paper"):
#         print("You win! 😎")
#     else:
#         print("You lose! 😭")
#
#     play_again = input("\nDo you want to play again? (y/n): ").lower()
#     if play_again != "y":
#         print("Thanks for playing 😏")
#         break
#






