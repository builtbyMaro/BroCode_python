import random
import string

chars = string.punctuation + string.digits + string.ascii_letters + " "
chars = list(chars)
key = ['j', 'L', 'n', 'v', 'Y', 'i', '#', 'r', 'O', 'k', 'p', 'P', '@', '&', 'g', 'T', '+', '\\', 'A', '8', '?', 'J', 'R', ']', 'H', '.', 't', '(', '^', '}', 'F', 'o', 'm', '4', 's', '[', 'a', 'q', ':', 'e', 'w', 'f', "'", 'N', 'U', 'G', '%', '|', 'B', 'I', '6', '~', 'c', '_', 'u', ',', '-', '"', 'X', ' ', '5', 'Q', '=', '>', 'Z', 'b', 'E', '/', 'V', 'C', 'D', '`', 'd', 'y', '<', '9', 'h', '!', ';', '2', '7', 'x', 'S', 'K', '{', 'l', '1', 'M', '0', '*', 'z', '$', 'W', '3', ')']

# ENCRYPTION
plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"Original message: {plain_text}")
print(f"Encrypted message: {cipher_text}")


#DECRYPTION

cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"Encrypted message: {cipher_text}")
print(f"Original message: {plain_text}") 