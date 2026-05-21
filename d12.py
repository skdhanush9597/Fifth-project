# Secure Credential Storage using Fernet Encryption
# Install cryptography library:
# pip install cryptography

from cryptography.fernet import Fernet
import json
import os

KEY_FILE = "secret.key"
DATA_FILE = "credentials.json"

# Generate key
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)

# Load key
def load_key():
    return open(KEY_FILE, "rb").read()

# Encrypt and store credentials
def store_credentials(username, password):
    key = load_key()
    cipher = Fernet(key)

    encrypted_password = cipher.encrypt(password.encode()).decode()

    data = {
        "username": username,
        "password": encrypted_password
    }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file)

    print("Credentials stored securely!")

# Read and decrypt credentials
def read_credentials():
    key = load_key()
    cipher = Fernet(key)

    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    decrypted_password = cipher.decrypt(
        data["password"].encode()
    ).decode()

    print("\nStored Credentials")
    print("------------------")
    print("Username:", data["username"])
    print("Password:", decrypted_password)

# Main
if not os.path.exists(KEY_FILE):
    generate_key()

username = input("Enter username: ")
password = input("Enter password: ")

store_credentials(username, password)

read_credentials()
