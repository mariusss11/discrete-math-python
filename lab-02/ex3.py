
# A password is considered Strong if:
# Length: at least 8 characters - at most 20 characters.
# Diversity: at least 1 [a-z], 2 [A-Z], and 2 [0-9].
# No Echoes: ("aa" is invalid, "aba" is valid).
# No Sequences: ( "ab", "12", "YZ" are invalid. "ac", "13", "YZA" are valid).

# Replace: Cost 1
# Insert: Cost 2
# Delete: Cost 3

REPLACE_COST = 1
INSERT_COST = 2
DELETE_COST = 3



def is_invalid_pair(first_char, second_char):
    return (
        check_echoes(first_char, second_char)
        or check_sequences(first_char, second_char)
    )

def check_sequences(first_char, second_char):
    # print("Checking the char to see if they are in a sequence")
    # print(first_char + " " + str(ord(first_char)))
    # print(second_char + " " + str(ord(second_char)))
    return ord(first_char) + 1 == ord(second_char)


def check_echoes(first_char, second_char):
    return ord(first_char) == ord(second_char)


passwd = input()

cost = 0
needed_replacements = 0

print("Your password is: " + passwd)

length = len(passwd)
missing_length = max(0, 8 - length)
excess_length = max(0, length - 20)

no_of_lowercase = 0
no_of_uppercase = 0
no_of_digits = 0

no_of_echoes = 0
no_of_sequences = 0


for char in passwd:
    if 'a' <= char <= 'z':
        no_of_lowercase += 1

    elif 'A' <= char <= 'Z':
        no_of_uppercase += 1

    elif '0' <= char <= '9':
        no_of_digits += 1

missing_lowercase = max(0, 1 - no_of_lowercase)
missing_uppercase = max(0, 2 - no_of_uppercase)
missing_digits = max(0, 2 - no_of_digits)

missing_types = (
    missing_lowercase
    + missing_uppercase
    + missing_digits
)

#
i = 0
while i < length - 1:
    if is_invalid_pair(passwd[i], passwd[i + 1]):
        needed_replacements += 1
        i += 2
    else:
        i += 1

print()
print("================================")
print("After analysis we understood")
print("Length: " + str(length))
print("Lowercase: " +  str(no_of_lowercase))
print("Uppercase " + str(no_of_uppercase))
print("Echoes " + str(no_of_echoes))
print("Sequences: " + str(no_of_sequences))


if length < 8:
    cost += missing_length * INSERT_COST

    missing_types = max(0, missing_types - missing_length)

elif length > 20:
    cost += excess_length * DELETE_COST

cost += missing_types * REPLACE_COST

print()
print("=============================")
print("The cost is: " + str(cost))


