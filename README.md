# Caesar Cipher Encryption and Decryption Tool

## Prodigy Infotech - Cyber Security Internship

### Task 01: Implement Caesar Cipher

This project implements a Caesar Cipher encryption and decryption
tool using Python.

The program allows users to enter a message and a shift value to
encrypt and decrypt text. It also demonstrates how a weak
classical cipher can be attacked using a brute-force technique.

## Objectives

- Understand the basic concepts of cryptography.
- Implement encryption and decryption.
- Understand the role of a cryptographic key.
- Demonstrate a brute-force attack.
- Understand the security limitations of classical ciphers.

## Features

- Encrypt text using Caesar Cipher.
- Decrypt encrypted text.
- User-defined shift value from 0 to 25.
- Supports uppercase and lowercase letters.
- Preserves spaces, numbers and special characters.
- Input validation for the shift value.
- Brute-force attack demonstration.
- Security information about Caesar Cipher.

## Technologies Used

- Python 3
- Caesar Cipher
- Basic Cryptography Concepts
- Command Line Interface

## How Caesar Cipher Works

Caesar Cipher is a substitution cipher in which each alphabetic
character is shifted by a fixed number of positions.

For example, using a shift value of 3:

Plaintext:

Hello World

Ciphertext:

Khoor Zruog

The encryption formula is:

E(x) = (x + k) mod 26

The decryption formula is:

D(x) = (x - k) mod 26

Where:

- x represents the position of the character.
- k represents the shift value.
- 26 represents the number of letters in the English alphabet.

## Encryption Example

Input:

Message: Hello World

Shift: 3

Output:

Khoor Zruog

## Decryption Example

Input:

Encrypted Message: Khoor Zruog

Shift: 3

Output:

Hello World

## Brute-Force Attack

The program includes a brute-force attack demonstration.

Caesar Cipher has only 26 possible shift values. Therefore,
an attacker can try every possible key until the original
message is identified.

For example:

Ciphertext:

KHOOR

Correct result:

Shift 3: HELLO

This demonstrates why Caesar Cipher is considered weak.

## Security Analysis

Caesar Cipher is not suitable for protecting real confidential
information.

Its main weaknesses are:

1. Very small key space.
2. Vulnerable to brute-force attacks.
3. Vulnerable to frequency analysis.
4. Does not provide modern cryptographic security.

This project is intended for educational purposes and to
understand basic cryptography and cybersecurity concepts.

## Project Structure

PRODIGY_CS_01/

├── caesar_cipher.py

├── README.md

└── screenshots/

    ├── encryption.png

    ├── decryption.png

    └── brute_force.png

## How to Run

Make sure Python 3 is installed.

Open the project folder in a terminal and run:

python caesar_cipher.py

Then select an option from the menu.

## Screenshots

### Encryption

The program encrypts a message using a user-defined shift value.

### Decryption

The program decrypts the ciphertext using the correct shift value.

### Brute-Force Attack

The program attempts all possible Caesar Cipher shifts to
demonstrate the weakness of the cipher.

## Conclusion

This project demonstrates the basic principles of encryption,
decryption, cryptographic keys and brute-force attacks using
the Caesar Cipher algorithm.

Although Caesar Cipher is not secure for modern applications,
it provides a useful introduction to classical cryptography
and cybersecurity concepts.