# shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("Enter food to Buy (q to quit) : ")
    if food.lower() == "q": ## in case any word(or q) is capital
        break ## we add this 'break' , we can go to else func and again go to if func
    else :
        price = float(input(f"Enter the price of {food}: $"))
        foods.append(food) ## foods to add in list in case we use the list to print on the last
        prices.append(price)

print("------YOUR CART-------- ")

for food in foods:
    print(f"Your Foods are {food}")

for price in prices:
    total += price ## it will total ur price in the beginning we assign total equal to 0

print()
print(f"Your total is ${total}")