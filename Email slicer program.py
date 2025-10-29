email = input("Enter your email : ")

index = email.index("@") ## .index() user for slicing ,for ex @ ek baad word alag alag ho jaegenge

username = email[:index]
domain = email[index + 1:]

print(f"your username is {username} and domain is {domain}")