# https://www.geeksforgeeks.org/python/writing-to-file-in-python/
def carpet(n):
    pattern = ['#']
    for i in range(n):
        pattern = [x + x + x for x in pattern] + [x + x.replace("#", " ") + x for x in pattern] + [x + x + x for x in pattern]

    result = "\n".join(pattern)
    print(result)

    with open("carpet.txt", "w") as f:
        f.write(result)

nr = int(input())
carpet(nr)

