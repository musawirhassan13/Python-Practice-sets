def letter_to_num(letter):
    """Convert a letter to a number (A=0 ... Z=25)"""
    return ord(letter.upper()) - ord('A')

def num_to_letter(number, is_upper):
    """Convert number (0-25) back to letter, keeping case"""
    base = ord('A') if is_upper else ord('a')
    return chr((number % 26) + base)

def caesar_decrypt_with_spaces(ciphertext, shift):
    decrypted = ''
    for char in ciphertext:
        if char.isalpha():
            is_upper = char.isupper()
            num = letter_to_num(char)
            shifted = (num - shift) % 26
            decrypted += num_to_letter(shifted, is_upper)
        else:
            # Keep spaces, punctuation, numbers, etc.
            decrypted += char
    return decrypted

def main():
    print("=== Caesar Cipher Decryption Tool ===")
    encrypted_message = input("Enter your encrypted message: ")
    shift = int(input("Enter the shift value (k): "))

    result = caesar_decrypt_with_spaces(encrypted_message, shift)
    print("\n🔓 Decrypted Message with Spaces:")
    print(result)

if __name__ == "__main__":
    main()
