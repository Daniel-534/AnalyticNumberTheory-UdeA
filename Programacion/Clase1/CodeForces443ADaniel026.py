s = input()
conjunto = set()
actual = ""

for char in s:
    if char not in "{}, ":
        actual += char
    elif actual:
        conjunto.add(actual)
        actual = ""

print(len(conjunto))
