# Duplicate File Detector
# Finds duplicate files in a folder using SHA256 hash

import os
import hashlib

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None


def find_duplicates(folder_path):
    hashes = {}
    duplicates = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)

            file_hash = calculate_hash(file_path)

            if file_hash:
                if file_hash in hashes:
                    duplicates.append((file_path, hashes[file_hash]))
                else:
                    hashes[file_hash] = file_path

    return duplicates


# Main Program
folder = input("Enter folder path: ")

if os.path.exists(folder):
    duplicate_files = find_duplicates(folder)

    if duplicate_files:
        print("\nDuplicate Files Found:\n")

        for dup, original in duplicate_files:
            print(f"Duplicate : {dup}")
            print(f"Original  : {original}")
            print("-" * 50)

    else:
        print("\nNo duplicate files found.")

else:
    print("Invalid folder path.")
