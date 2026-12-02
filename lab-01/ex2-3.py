
a = input()
b = input()
c = input()
# a, b = input().split()

# print(a)
# print(b)

a_boolean = bool(a.lower() == "true" or a == "1")
b_boolean = bool(b.lower() == "true" or b == "1")
c_boolean = bool(c.lower() == "true" or c == "1")

# print(a_boolean)
# print(b_boolean)

result_one = (a_boolean and b_boolean) or (not a_boolean and not b_boolean)
result = (result_one and c_boolean) or (not result_one and not c_boolean)

print("XNOR:", "1" if result else "0")