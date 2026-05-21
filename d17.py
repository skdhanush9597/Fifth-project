# Caesar Cipher Decryption Program

def caesar_decrypt(text, shift):
    decrypted_text = ""

    for char in text:
        if char.isalpha():
            # Check uppercase or lowercase
            start = ord('A') if char.isupper() else ord('a')

            # Decrypt character
            decrypted_char = chr((ord(char) - start - shift) % 26 + start)

            decrypted_text += decrypted_char
        else:
            # Keep spaces and symbols unchanged
            decrypted_text += char

    return decrypted_text


# User Input
cipher_text = input("Enter encrypted text: ")
shift = int(input("Enter shift value: "))

# Decryption
plain_text = caesar_decrypt(cipher_text, shift)

print("Decrypted Text:", plain_text)
