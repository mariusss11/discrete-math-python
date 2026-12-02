number = int(input())
digits = []

# turn the number in an array of chars
for char in str(number):
    digits.append(char)

n = len(digits)

pivotIndex = None

# n = 5
# 3 4 5 6 7
# 0 1 2 3 4

# start, end, step
for i in range(n - 2, -1, -1):
    print("Checking:", digits[i], ">", digits[i + 1])

    if digits[i] > digits[i + 1]:
        pivotIndex = i
        pivot = digits[i]
        break

if pivotIndex is None:
    print("No smaller number exists")

else:
    # all numbers after pivot index
    afterPivot = digits[pivotIndex + 1:]

    # check for the largest number in the afterPivot that is smaller than the pivot itself 
    swapDigit = None
    for i in afterPivot:
        if i < pivot:
            # if the swapDigit has not been changed or we found a bigger number
            if swapDigit is None or i > swapDigit:
                swapDigit = i

    # Find the index of swapDigit
    swapIndex = digits.index(swapDigit, pivotIndex + 1)

    # change the pivot
    temp = digits[pivotIndex]
    digits[pivotIndex] = digits[swapIndex]
    digits[swapIndex] = temp

    # sort the numbers descending for getting the biggest possible number
    digits[pivotIndex + 1:] = sorted(digits[pivotIndex + 1:], reverse=True)

    result = ''.join(digits)
    print(result)
