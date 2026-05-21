# Detect Login Attempts

correct_username = "admin"
correct_password = "1234"

max_attempts = 3
attempts = 0

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Login Successful!")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts
        print(f"Login Failed! Attempts left: {remaining}")

if attempts == max_attempts:
    print("Too many failed attempts! Account locked.")
