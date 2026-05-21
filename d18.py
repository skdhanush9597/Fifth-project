# XOR Encryption and Decryption in Python

def xor_cipher(text, key):
    result = ""

    for char in text:
        result += chr(ord(char) ^ key)

    return result


# Input message
message = input("Enter message: ")

# Secret key
key = 12

# Encrypt
encrypted = xor_cipher(message, key)
print("Encrypted Text:", encrypted)

# Decrypt
decrypted = xor_cipher(encrypted, key)
print("Decrypted Text:", decrypted)
