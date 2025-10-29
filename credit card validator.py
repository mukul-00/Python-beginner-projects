# Credit Card Validator

sum_odd_digits = 0
sum_even_digits = 0
total = 0

# Step 1 : replace "-" or " " to "" & reverse the digits so we can add from right to left
card_number = input("Enter a credit card: ")
card_number = card_number.replace("-", "")
card_number = card_number.replace(" ", "")
card_number = card_number[::-1]

# Step 2 : Add all digits in the odd places from right to left
for x in card_number[::2]:
    sum_odd_digits += int(x) #int(x) isliye kiya kyuki ye x ko string samaj rha tha

# Step 3 : Double every 2nd digit from right to left
#          (if result is a two digit no,add 2 digit no. to get the single digit)
for x in card_number[1::2]:
    x = int(x) * 2
    if x >= 10:
        sum_even_digits += (1 + (x % 10)) # no. = 18 so 1 + 18%10(18/10 gives remainder 8) therefore 1 + 8 = 9
    else:
        sum_even_digits += x

# Step 4 : sum the total of step 2 and step 3
total = sum_odd_digits + sum_even_digits

# Step 5 : if the sum is divisible by 10 then credit card is valid
if x % 10 == 0:
    print("Valid")
else:
    print("Invalid")