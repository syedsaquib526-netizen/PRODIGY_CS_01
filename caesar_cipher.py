"""
PRODIGY_CS_01
Caesar Cipher Encryption and Decryption Tool

Cyber Security Internship - Prodigy Infotech

Description:
This program implements the Caesar Cipher algorithm.
It allows users to:
1. Encrypt a message
2. Decrypt a message
3. Perform brute-force analysis
4. Learn about the security limitations of Caesar Cipher

Note:
Caesar Cipher is a classical educational cipher.
It should NOT be used to protect real confidential information.
"""

# ---------------------------------------------------------
# DISPLAY BANNER
# ---------------------------------------------------------

def display_banner():
    print("=" * 65)
    print("       CAESAR CIPHER - CYBER SECURITY TOOL")
    print("=" * 65)
    print("       Prodigy Infotech - Task 01")
    print("=" * 65)


# ---------------------------------------------------------
# VALIDATE SHIFT VALUE
# ---------------------------------------------------------

def get_shift():
    """
    Gets a valid integer shift value from the user.
    """

    while True:
        try:
            shift = int(input("Enter shift value (0-25): "))

            if 0 <= shift <= 25:
                return shift

            print("Error: Shift must be between 0 and 25.")

        except ValueError:
            print("Error: Please enter a valid number.")


# ---------------------------------------------------------
# ENCRYPTION FUNCTION
# ---------------------------------------------------------

def encrypt_message(message, shift):
    """
    Encrypts a message using Caesar Cipher.

    Each alphabetic character is shifted forward
    by the specified number.
    """

    encrypted_message = ""

    for character in message:

        # Check whether the character is an alphabet
        if character.isalpha():

            # Handle uppercase letters
            if character.isupper():
                start = ord('A')

            # Handle lowercase letters
            else:
                start = ord('a')

            # Caesar Cipher mathematical formula
            encrypted_character = chr(
                (ord(character) - start + shift) % 26 + start
            )

            encrypted_message += encrypted_character

        else:
            # Keep spaces, numbers and symbols unchanged
            encrypted_message += character

    return encrypted_message


# ---------------------------------------------------------
# DECRYPTION FUNCTION
# ---------------------------------------------------------

def decrypt_message(message, shift):
    """
    Decrypts a Caesar Cipher message.

    Decryption is performed by shifting characters
    backward using the same key.
    """

    decrypted_message = ""

    for character in message:

        if character.isalpha():

            if character.isupper():
                start = ord('A')
            else:
                start = ord('a')

            # Shift backwards for decryption
            decrypted_character = chr(
                (ord(character) - start - shift) % 26 + start
            )

            decrypted_message += decrypted_character

        else:
            decrypted_message += character

    return decrypted_message


# ---------------------------------------------------------
# BRUTE FORCE ATTACK
# ---------------------------------------------------------

def brute_force_attack(ciphertext):
    """
    Attempts every possible Caesar Cipher key.

    Since Caesar Cipher has only 26 possible shifts,
    an attacker can easily test all possible keys.
    """

    print("\n" + "=" * 65)
    print("             BRUTE FORCE ANALYSIS")
    print("=" * 65)

    print("\nCiphertext:")
    print(ciphertext)

    print("\nPossible decryptions:\n")

    for shift in range(26):

        possible_message = decrypt_message(ciphertext, shift)

        print(f"Shift {shift:2}: {possible_message}")


# ---------------------------------------------------------
# SECURITY INFORMATION
# ---------------------------------------------------------

def security_information():

    print("\n" + "=" * 65)
    print("              SECURITY INFORMATION")
    print("=" * 65)

    print("""
Caesar Cipher is a substitution cipher.

Security Strength:
- Very low
- Only 26 possible shifts
- Can easily be broken using brute-force attacks
- Vulnerable to frequency analysis
- Not suitable for real-world confidential data

Educational Purpose:
- Understanding encryption
- Understanding decryption
- Learning cryptographic keys
- Understanding brute-force attacks
- Understanding weaknesses of classical ciphers
""")


# ---------------------------------------------------------
# ENCRYPT MESSAGE
# ---------------------------------------------------------

def encryption_process():

    print("\n" + "=" * 65)
    print("                 ENCRYPTION")
    print("=" * 65)

    message = input("Enter message to encrypt: ")

    if not message.strip():
        print("Error: Message cannot be empty.")
        return

    shift = get_shift()

    encrypted = encrypt_message(message, shift)

    print("\n--- Encryption Result ---")
    print("Original Message :", message)
    print("Shift / Key      :", shift)
    print("Encrypted Message:", encrypted)


# ---------------------------------------------------------
# DECRYPT MESSAGE
# ---------------------------------------------------------

def decryption_process():

    print("\n" + "=" * 65)
    print("                 DECRYPTION")
    print("=" * 65)

    message = input("Enter encrypted message: ")

    if not message.strip():
        print("Error: Message cannot be empty.")
        return

    shift = get_shift()

    decrypted = decrypt_message(message, shift)

    print("\n--- Decryption Result ---")
    print("Encrypted Message:", message)
    print("Shift / Key       :", shift)
    print("Decrypted Message :", decrypted)


# ---------------------------------------------------------
# BRUTE FORCE PROCESS
# ---------------------------------------------------------

def brute_force_process():

    print("\n" + "=" * 65)
    print("              BRUTE FORCE ATTACK")
    print("=" * 65)

    ciphertext = input("Enter encrypted message: ")

    if not ciphertext.strip():
        print("Error: Message cannot be empty.")
        return

    brute_force_attack(ciphertext)


# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------

def main():

    display_banner()

    while True:

        print("\n")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Brute Force Attack")
        print("4. Security Information")
        print("5. Exit")

        print("-" * 65)

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            encryption_process()

        elif choice == "2":
            decryption_process()

        elif choice == "3":
            brute_force_process()

        elif choice == "4":
            security_information()

        elif choice == "5":
            print("\nThank you for using the Caesar Cipher Tool.")
            print("Exiting program...")
            break

        else:
            print("\nInvalid choice!")
            print("Please select an option from 1 to 5.")


# ---------------------------------------------------------
# PROGRAM START
# ---------------------------------------------------------

if __name__ == "__main__":
    main()