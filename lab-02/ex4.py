# Problem 4: Shortest Palindrome (no external or standard libraries used)


def is_palindrome(string):
    length = len(string)
    for i in range(length // 2):
        if string[i] != string[length - i - 1]:
            return False
    return True


def shortest_palindrome(string):
    """
    Finds the longest palindromic prefix of `string`, then prepends
    the reverse of the remaining suffix to form the shortest palindrome.
    """
    length = len(string)
    for end in range(length, 0, -1):
        if is_palindrome(string[:end]):
            suffix_to_prepend = string[end:][::-1]
            return suffix_to_prepend + string
    return string


def main():
    string = input("Enter string: ")
    print("Your input is:", string)
    result = shortest_palindrome(string)
    print("Shortest palindrome:", result)


if __name__ == "__main__":
    main()
