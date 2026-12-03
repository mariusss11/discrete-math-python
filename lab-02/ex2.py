import os

# Hardcoded RSA keys
N = 3233
ENCRYPTION_KEY = 17
DECRYPTION_KEY = 2753


def encrypt(string):
    encrypted = []

    for char in string.encode("utf-8"):
        encrypted_char = (char ** ENCRYPTION_KEY) % N
        encrypted.append(encrypted_char)

    return encrypted


def decrypt(encrypted):
    decrypted = []

    for char in encrypted:
        decrypted_char = (char ** DECRYPTION_KEY) % N
        decrypted.append(decrypted_char)

    return bytes(decrypted).decode("utf-8")


def check(string):
    encrypted = encrypt(string)
    decrypted = decrypt(encrypted)

    print("Original: ", string)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)

    return string == decrypted


while True:
    print()
    print("============================")
    print("          RSA MENU")
    print("============================")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Check")
    print("0. Exit")
    print("============================")

    option = input("Choose an option: ")
    os.system("clear")

    if option == "1":
        string = input("Enter your message: ")

        encrypted = encrypt(string)

        print("Encrypted message:", encrypted)

    elif option == "2":
        string = input("Enter the encrypted message: ")

        # Remove brackets and commas
        string = string.replace("[", "")
        string = string.replace("]", "")
        string = string.replace(",", " ")

        try:
            encrypted = []

            for char in string.split():
                value = int(char)

                if value < 0 or value >= N:
                    raise ValueError

                encrypted.append(value)

            decrypted = decrypt(encrypted)

            print("Decrypted message:", decrypted)

        except ValueError:
            print("Invalid encrypted message!")

    elif option == "3":
        string = input("Enter your message: ")

        if check(string):
            print("SUCCESS: The messages are identical!")
        else:
            print("FAILED: The messages are different!")

    elif option == "0":
        print("Exiting program...")
        break

    else:
        print("Invalid option!")