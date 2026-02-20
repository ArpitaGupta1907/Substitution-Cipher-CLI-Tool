import random
import string

chars = string.punctuation + string.digits + string.ascii_letters + " "
chars = list(chars)

key = chars.copy()
random.shuffle(key)

encrypt_dict = dict(zip(chars, key))
decrypt_dict = dict(zip(key, chars))

# ENCRYPT
plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    cipher_text += encrypt_dict.get(letter, letter)

print("Encrypted:", cipher_text)

# DECRYPT
cipher_input = input("Enter a message to decrypt: ")
decrypted_text = ""

for letter in cipher_input:
    decrypted_text += decrypt_dict.get(letter, letter)

print("Decrypted:", decrypted_text)

