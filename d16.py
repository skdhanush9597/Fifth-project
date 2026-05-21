# Caesar Cipher Encryption Program

def caesar_encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            # Check uppercase or lowercase
            start = ord('A') if char.isupper() else ord('a')
            
            # Shift character
            encrypted_char = chr((ord(char) - start + shift) % 26 + start)
            result += encrypted_char
        else:
            # Keep spaces and symbols unchanged
            result += char

    return result


# User Input
message = input("Enter message: ")
shift = int(input("Enter shift value: "))

encrypted_message = caesar_encrypt(message, shift)

print("Encrypted Message:", encrypted_message)
