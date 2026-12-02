unique = []
for item in input().split():
    # remove duplicates
    if item not in unique:
        unique.append(item)

# power set
result = [[]]
for item in unique:
    old = []
    for subset in result:
        old.append(subset)
    for subset in old:
        result.append(subset + [item])


        # print(subset + [item])
        # print(len(subset + [item]) == 3)

        # if ((int(len(subset + [item])) == 3) or (int(len(subset + [item])) == 4)):
        #     result.append(subset + [item])

        # print(len(subset + [item]))
        # if ((len(subset + [item]) == 3) or (len(subset + [item]) == 4)):
            # result.append(subset + [item])

print("=================")
print("[" + ", ".join("[" + ", ".join(subset) + "]" for subset in result if len(subset) == 3 or len(subset) == 4) + "]  ")