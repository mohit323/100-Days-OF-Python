alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]


def encode(message, shift_no):
    encrypted = []

    for letter in message:
        if letter in alphabet:
            encrypted.append(alphabet[(alphabet.index(letter) + shift_no) % 26])
        else:
            encrypted.append(letter)

    return "".join(encrypted)

def decode(message, shift_no):
    return encode(message, -shift_no)


print("Welcome To Caesar Cipher")

while True:

    choice = input("\nType 'encode' to encrypt or 'decode' to decrypt: ").lower()

    if choice not in ["encode", "decode"]:
        print("Invalid choice. Try again.")
        continue

    message = input("Enter your message: ").lower()
    shift_no = int(input("Enter the number of shifts: "))

    if choice == "encode":
        encoded_message = encode(message, shift_no)
        print(f"Encoded message: {encoded_message}")

    elif choice == "decode":
        decoded_message = decode(message, shift_no)
        print(f"Decoded message: {decoded_message}")

    restart = input("\nDo you want to continue? (yes/no): ").lower()

    if restart != "yes":
        print("Goodbye!")
        break