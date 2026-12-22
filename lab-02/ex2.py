from math import gcd, isqrt


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False

    return True


def generate_keys(p, q, e=None):
    if not is_prime(p) or not is_prime(q):
        raise ValueError("Both numbers must be prime!")

    if p == q:
        raise ValueError("Prime numbers must be different!")

    n = p * q
    phi = (p - 1) * (q - 1)

    if n <= 255:
        raise ValueError("N must be greater than 255!")

    if e is None:
        e = 3
        while gcd(e, phi) != 1:
            e += 2

    if not 1 < e < phi or gcd(e, phi) != 1:
        raise ValueError("Invalid public exponent!")

    d = pow(e, -1, phi)

    return n, e, d, phi


def encrypt(string, e, n):
    k = len(str(n))
    encrypted = ""

    for char in string.encode("utf-8"):
        value = pow(char, e, n)
        encrypted += str(value).zfill(k)

    return encrypted


def decrypt(string, d, n):
    k = len(str(n))
    decrypted = []

    if not string.isascii() or not string.isdigit() or len(string) % k != 0:
        raise ValueError

    for i in range(0, len(string), k):
        value = int(string[i:i+k])

        if value >= n:
            raise ValueError

        decrypted.append(pow(value, d, n))

    return bytes(decrypted).decode("utf-8")


def check(string, e, d, n):
    encrypted = encrypt(string, e, n)
    decrypted = decrypt(encrypted, d, n)

    print("Original: ", string)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)

    return string == decrypted


def main():
    p, q = 61, 53
    n, e, d, phi = generate_keys(p, q, e=17)

    while True:
        print()
        print("============================")
        print("          RSA MENU")
        print("============================")
        print(f"Current keys: N={n}, e={e}, d={d}")
        print("----------------------------")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Check (Encrypt & Decrypt)")
        print("4. Generate new keys from primes p, q")
        print("0. Exit")
        print("============================")

        option = input("Choose an option: ").strip()

        if option == "1":
            string = input("Enter your message: ")
            encrypted = encrypt(string, e, n)
            print("Encrypted message:", encrypted)

        elif option == "2":
            string = input("Enter the encrypted message: ").strip()

            try:
                decrypted = decrypt(string, d, n)
                print("Decrypted message:", decrypted)

            except ValueError:
                print("Invalid encrypted message!")

        elif option == "3":
            string = input("Enter your message: ")

            if not string:
                print("Empty message!")
                continue

            if check(string, e, d, n):
                print("SUCCESS: The messages are identical!")
            else:
                print("FAILED: The messages are different!")

        elif option == "4":
            try:
                new_p = int(input("Enter first prime p: "))
                new_q = int(input("Enter second prime q: "))

                custom_e = input(
                    "Enter public exponent e (leave blank for auto): "
                ).strip()

                new_e = int(custom_e) if custom_e else None

                n, e, d, phi = generate_keys(new_p, new_q, new_e)
                p, q = new_p, new_q

                print(f"Generated keys: p={p}, q={q}, N={n}, "
                      f"phi(N)={phi}, e={e}, d={d}")

            except ValueError as err:
                print("Key generation failed:", err)

        elif option == "0":
            print("Exiting program...")
            break

        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()
