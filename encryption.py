import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

# print(f"Chars: {chars}")
# print(f"Key  : {key}")

# ENCRYPT
plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter) #find index of each letter in chars,mtlb chars list mein jaake plain_text letter ke liye char uthaega
    cipher_text += key[index] # add new char to the cipher_text

print(f"original message: {plain_text}")
print(f"encrypt message: {cipher_text}")

# DECRYPT
cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"encrypt message: {cipher_text}")
print(f"original message: {plain_text}")

