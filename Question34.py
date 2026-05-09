# Python Program to encrypt and decrypt
# a message using Caesar Cipher technique

# Function for encryption
def encrypt(message, shift):

    encrypted_message = ""

    for ch in message:

        # Encrypting uppercase letters
        if ch.isupper():

            encrypted_message += chr((ord(ch) - 65 + shift) % 26 + 65)

        # Encrypting lowercase letters
        elif ch.islower():

            encrypted_message += chr((ord(ch) - 97 + shift) % 26 + 97)

        # Keeping spaces and symbols unchanged
        else:

            encrypted_message += ch

    return encrypted_message


# Function for decryption
def decrypt(message, shift):

    decrypted_message = ""

    for ch in message:

        # Decrypting uppercase letters
        if ch.isupper():

            decrypted_message += chr((ord(ch) - 65 - shift) % 26 + 65)

        # Decrypting lowercase letters
        elif ch.islower():

            decrypted_message += chr((ord(ch) - 97 - shift) % 26 + 97)

        # Keeping spaces and symbols unchanged
        else:

            decrypted_message += ch

    return decrypted_message


# Taking input from user
message = input("Enter message: ")

shift = int(input("Enter shift value: "))

# Encrypting message
encrypted_text = encrypt(message, shift)

# Decrypting message
decrypted_text = decrypt(encrypted_text, shift)

# Displaying results
print("\nEncrypted Message:")
print(encrypted_text)

print("\nDecrypted Message:")
print(decrypted_text)

"""
Sample Input:
Enter message: Hello World
Enter shift value: 3

Sample Output:

Encrypted Message:
Khoor Zruog

Decrypted Message:
Hello World
"""