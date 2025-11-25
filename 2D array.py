
# fruits =     ["apple", "banana", "kiwi", "grapes"]
# vegetables = ["carrots", "potatoes", "spinach", "garlic"]
# meats =      ["chicken", 'fish', "turkey", "salmon"]
#
# groceries = [fruits, vegetables, meats]
#
# print(groceries[0][0]) # output -> apple

#--------------we can also do using for loop ---------------------

groceries = [["apple", "banana", "kiwi", "grapes"],
             ["carrots", "potatoes", "spinach", "garlic"],
             ["chicken", 'fish', "turkey", "salmon"]]

for collection in groceries:
    for food in collection:
        print(food, end=" ")
    print() # gap after every collection

num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7, 8, 9),
           ("*", 0, "#"))

for row in num_pad:
    # convert entire row to a list of strings first
    row_string = [str(x) for x in row]
    print("".join(row_string))

#----------another method for for-loop -------------
for row in num_pad:
    for num in row:
        print(num)
    print()



