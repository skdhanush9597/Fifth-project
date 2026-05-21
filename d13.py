# File Integrity Checker using SHA256
# Save as: file_integrity_checker.py

import hashlib
import os

# Function to calculate SHA256 hash
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        return None

# Main program
print("=== File Integrity Checker ===")

file_path = input("Enter file path: ")

if not os.path.exists(file_path):
    print("File not found!")
else:
    original_hash = calculate_hash(file_path)

    print("\nOriginal SHA256 Hash:")
    print(original_hash)

    input("\nModify the file if needed and press Enter to continue...")

    new_hash = calculate_hash(file_path)

    print("\nNew SHA256 Hash:")
    print(new_hash)

    # Compare hashes
    if original_hash == new_hash:
        print("\nFile Integrity Verified ✅")
        print("No changes detected.")
    else:
        print("\nWarning ⚠️")
        print("File has been modified!")
