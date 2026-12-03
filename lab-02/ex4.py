


def print_string(string):
    is_palindrome = True
    length = len(string)
    i = 0
    for i in range(0, int(length / 2), 1):
        print(str(i) + " " + string[i])


def check_palindrome(string):
    is_palindrome = True
    length = len(string)
    i = 0
    for i in range(0, int(length / 2), 1):
        if (not (string[i] == string[length - i - 1])):
            is_palindrome = False
            break
    return is_palindrome

string = input()
print("Your inpus is: " + string)

# check if the input is palindrome
if (check_palindrome(string)):
    print(string)
    exit()


length = len(string)
added_chars = ""


for i in range(length - 1, -1, -1):
    added_chars += string[i]

    new_string = added_chars + string

    if check_palindrome(new_string):
        print(new_string)
        break


    
