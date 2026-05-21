# Directory Scanner
# Scans all files and folders inside a given directory

import os

def scan_directory(path):
    print(f"\nScanning Directory: {path}\n")

    try:
        for root, dirs, files in os.walk(path):
            print(f"\nCurrent Folder: {root}")

            # Print folders
            for folder in dirs:
                print(f"[DIR]  {folder}")

            # Print files
            for file in files:
                file_path = os.path.join(root, file)
                size = os.path.getsize(file_path)

                print(f"[FILE] {file}  | Size: {size} bytes")

    except Exception as e:
        print("Error:", e)


# Example Usage
directory = input("Enter directory path to scan: ")
scan_directory(directory)
