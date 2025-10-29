#concession stand program

menu = {"chips": 20.00,
        "cold drink": 30.00,
        "popcorn": 40.00,
        "lemonade": 35.00,
        "fries": 59.00,
        "pizza": 249.00}

cart = []
not_found = []  # 👈 new list for unavailable items
total = 0

print("---------MENU-----------")
for key, value in menu.items():
    print(f"{key:10}: ₹{value:.2f}")
print("------------------------")

while True:
    food = input("select an item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None: ## dict.get(key) is a safe way to check if a key exists in a dictionary.
        cart.append(food)
        print(f"{food} added to your cart")
    else :
        print(f"Sorry! {food} is not unavailable")
        not_found.append(food) # 👈 add invalid item to another list
print("---------YOUR ORDER-----------")

print("Items added in your cart: ")
for item in cart:
    print(f"- {item}")
for food in cart:
    total += menu.get(food) # [menu.get(food) -> It tries to get the value of that key]
print(f"Your total is ₹{total:.2f}")

if not_found:
    print("\nThe following items were unavailable:")
    for new_item in not_found:
        print(f"- {new_item}")
