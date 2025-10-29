# Dice roller program
# for dice to print in next line
# import random
#
# dice_art = {
#     1: (
#         "┌─────────┐\n"
#         "│         │\n"
#         "│    ●    │\n"
#         "│         │\n"
#         "└─────────┘"
#     ),
#     2: (
#         "┌─────────┐\n"
#         "│  ●      │\n"
#         "│         │\n"
#         "│      ●  │\n"
#         "└─────────┘"
#     ),
#     3: (
#         "┌─────────┐\n"
#         "│  ●      │\n"
#         "│    ●    │\n"
#         "│      ●  │\n"
#         "└─────────┘"
#     ),
#     4: (
#         "┌─────────┐\n"
#         "│  ●   ●  │\n"
#         "│         │\n"
#         "│  ●   ●  │\n"
#         "└─────────┘"
#     ),
#     5: (
#         "┌─────────┐\n"
#         "│  ●   ●  │\n"
#         "│    ●    │\n"
#         "│  ●   ●  │\n"
#         "└─────────┘"
#     ),
#     6: (
#         "┌─────────┐\n"
#         "│  ●   ●  │\n"
#         "│  ●   ●  │\n"
#         "│  ●   ●  │\n"
#         "└─────────┘"
#     )
# }
#
# dice = []
# total = 0
# num_of_dice = int(input("How many dice?: "))
#
# for _ in range(num_of_dice):
#     dice.append(random.randint(1, 6))
#
# for die in dice:
#     print(dice_art[die])
#
# total = sum(dice)
# print(f"Total: {total}")

# 🎲 Dice Roller Program
# the dice show side-by-side
import random

# Dice art (each line ends with \n for proper shape)
dice_art = {
    1: ("┌─────────┐\n"
        "│         │\n"
        "│    ●    │\n" 
        "│         │\n"
        "└─────────┘"),
    2: ("┌─────────┐\n"
        "│  ●      │\n"
        "│         │\n"
        "│      ●  │\n"
        "└─────────┘"),
    3: ("┌─────────┐\n"
        "│  ●      │\n"
        "│    ●    │\n"
        "│      ●  │\n"
        "└─────────┘"),
    4: ("┌─────────┐\n"
        "│  ●   ●  │\n"
        "│         │\n"
        "│  ●   ●  │\n"
        "└─────────┘"),
    5: ("┌─────────┐\n"
        "│  ●   ●  │\n"
        "│    ●    │\n"
        "│  ●   ●  │\n"
        "└─────────┘"),
    6: ("┌─────────┐\n"
        "│  ●   ●  │\n"
        "│  ●   ●  │\n"
        "│  ●   ●  │\n"
        "└─────────┘")
}

dice = []
total = 0

num_of_dice = int(input("How many dice?: "))

# Roll dice and store results
for i in range(num_of_dice):
    dice.append(random.randint(1, 6))

# Fix: Display dice side-by-side
# Split each dice art into separate lines
dice_lines = [dice_art[d].split("\n") for d in dice]

# Print all dice line by line
for line_index in range(5):  # each die has 5 lines
    for die in dice_lines:
        print(die[line_index], end="  ")  # space between dice
    print()  # move to next line after printing one row of all dice

# Calculate total
for die in dice:
    total += die

print(f"\nTotal: {total}")




