# Simple CLI Security Tool
# Features:
# 1. Password Strength Checker
# 2. SHA256 File Hash Generator
# 3. Basic XOR Encryption/Decryption

import hashlib
import os

# -----------------------------
# Password Strength Checker
# -----------------------------
def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()" for c in password):
        score += 1

    print("\nPassword Strength Result:")
    if score == 5:
        print("Strong Password")
    elif score >= 3:
        print("Medium Password")
    else:
        print("Weak Password")


# -----------------------------
# SHA256 File Hash Generator
# -----------------------------
def generate_file_hash(filepath):
    try:
        with open(filepath, "rb") as file:
            file_data = file.read()
            sha256_hash = hashlib.sha256(file_data).hexdigest()

        print("\nSHA256 Hash:")
        print(sha256_hash)

    except FileNotFoundError:
        print("File not found!")


# -----------------------------
# XOR Encryption / Decryption
# -----------------------------
def xor_encrypt_decrypt(text, key):
    result = ""

    for char in text:
        result += chr(ord(char) ^ key)

    return result


# -----------------------------
# CLI Menu
# -----------------------------
while True:
    print("\n===== CLI Security Tool =====")
    print("1. Password Strength Checker")
    print("2. Generate File SHA256 Hash")
    print("3. XOR Encrypt/Decrypt")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        password = input("Enter password: ")
        check_password_strength(password)

    elif choice == "2":
        filepath = input("Enter file path: ")
        generate_file_hash(filepath)

    elif choice == "3":
        text = input("Enter text: ")
        key = int(input("Enter numeric key: "))

        encrypted = xor_encrypt_decrypt(text, key)
        print("\nEncrypted Text:", encrypted)

        decrypted = xor_encrypt_decrypt(encrypted, key)
        print("Decrypted Text:", decrypted)

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
        
