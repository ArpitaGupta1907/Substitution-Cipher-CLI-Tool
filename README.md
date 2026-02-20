#  Simple Substitution Cipher in Python

This project is a basic **encryption and decryption program** built using Python.
It uses a **randomly shuffled substitution cipher** to encrypt and decrypt messages.

# How It Works

* A character set is created using:

  * Uppercase letters (`A-Z`)
  * Lowercase letters (`a-z`)
  * Digits (`0-9`)
  * Punctuation symbols
  * Space character
* The character set is randomly shuffled.
* Each original character is mapped to a new character (substitution cipher).
* The same mapping is used to:

  * Encrypt plaintext into ciphertext
  * Decrypt ciphertext back into plaintext

# Features

* Encrypt any message containing letters, numbers, punctuation, and spaces.
* Decrypt messages using the generated cipher key.
* Uses Python dictionaries for fast lookup.
* Simple and beginner-friendly implementation.

# Example

```
Enter a message to encrypt: Hello World
Encrypted: qT!!x 9xK!e

Enter a message to decrypt: qT!!x 9xK!e
Decrypted: Hello World
```

*(Note: Output will be different each time because the key is randomly shuffled.)*

# Important Note

Since the encryption key is randomly generated every time the program runs:

* You **must use the same session** to decrypt a message.
* If you restart the program, a new key is generated and old encrypted messages cannot be decrypted.

# Concepts Used

* Dictionaries in Python
* `zip()` function
* `random.shuffle()`
* String manipulation
* Substitution cipher logic

# Learning Purpose

This project is great for beginners learning:

* Basic cryptography concepts
* Python dictionaries
* Mapping and lookup techniques


