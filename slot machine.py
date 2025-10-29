# # Python slot machine  ⭐️⭐️ 2 methods ⭐️⭐️
#
# import random
#
# def spin_row():
#     symbols = ["🍒", "🍉", "🍋", "🔔", "⭐️"]
#
#     # results = []
#     # for symbol in range(3):
#     #     results.append(random.choice(symbols))
#     # return results
#     return[random.choice(symbols) for _ in range(3)]
#
# def print_row(row):
#     print("-----------------")
#     print(" | ".join(row))
#     print("-----------------")
#
# def get_payout(row, bet):
#     if row[0] == row[1] == row[2]:
#         if row[0] == "🍒":
#             return bet * 3
#         elif row[0] == "🍉":
#             return bet * 4
#         elif row[0] == "🍋":
#             return bet * 5
#         elif row[0] == "🔔":
#             return bet * 10
#         elif row[0] == "⭐️":
#             return bet * 20
#     return 0
#
# def main():
#     balance = 100
#     print("*************************")
#     print("Welcome to Pyhton Sots")
#     print("Symbols: 🍒 🍉 🍋 🔔 ⭐️ ")
#     print("*************************")
#
#     while balance > 0:
#         print(f"Current balance: ₹{balance}")
#         bet = input("Place your bet amount: ")
#
#         if not bet.isdigit(): ##bet must be a no. not an string
#             print("Please enter a valid number")
#             continue
#
#         bet = int(bet)
#
#         if bet > balance:
#             print("insufficient funds")
#             continue
#
#         if bet <= 0:
#             print("Bet must be greater than zero")
#             continue
#
#         balance -= bet
#
#         row = spin_row()
#         # print(row) ## changes
#         print("Spinning....\n")
#         print_row(row)
#
#         payout = get_payout(row, bet)
#         if payout > 0:
#             print(f"✨You won {payout}✨\n")
#         else:
#             print("❌ Sorry you lost the balance ❌\n")
#
#         balance += payout
#
#         print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
#         play_again = input("do you want to play again (Y/N): ").upper()
#         print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
#         if play_again != "Y":
#             break
#
#     print("■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■")
#     print(f"Game over! your total balance is ₹{balance}")
#     print("■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■")
#
#
# if __name__ == '__main__':
#     main()

import random

def spin():
    # 5 symbols to make it more fun
    symbols = ["🍒", "🍉", "🍋", "🔔", "⭐️"]
    # randomly choose 3 symbols for one spin
    return [random.choice(symbols) for _ in range(3)]

def main():
    balance = 100
    print("🎰 Welcome to the 5-Symbol Slot Machine 🎰")
    print("Symbols: 🍒  🍉  🍋  🔔  ⭐️")
    print("---------------------------------------")

    while balance > 0:
        print(f"Your balance: ₹{balance}")
        bet = input("Enter your bet amount: ")

        # Check if input is a number
        if not bet.isdigit():
            print("⚠️ Please enter a valid number!\n")
            continue

        bet = int(bet)

        # Validate bet
        if bet <= 0:
            print("⚠️ Bet must be greater than 0!\n")
            continue
        if bet > balance:
            print("⚠️ Not enough balance!\n")
            continue

        balance -= bet  # Deduct bet

        print("🎡 Spinning...\n")
        result = spin()
        print(" | ".join(result))  # Show the spin result
        print("---------------------------------------")

        # Check winnings
        if result[0] == result[1] == result[2]:
            symbol = result[0]
            if symbol == "🍒":
                win = bet * 3
            elif symbol == "🍉":
                win = bet * 4
            elif symbol == "🍋":
                win = bet * 5
            elif symbol == "🔔":
                win = bet * 10
            elif symbol == "⭐️":
                win = bet * 20

            balance += win
            print(f"🎉 Jackpot! You won ₹{win}! 🎉\n")
        else:
            print("😢 You lost this round!\n")

        # Ask if player wants to play again
        again = input("Play again? (Y/N): ").upper()
        print("---------------------------------------")
        if again != "Y":
            break

    print(f"🏁 Game over! Final balance: ₹{balance}")
    print("Thanks for playing! 🎲")

if __name__ == "__main__":
    main()
