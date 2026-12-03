n = int(input())
s = input()

conjunto = set()
for i in s:
    conjunto.add(i.lower())

print("YES" if len(conjunto) == 26 else "NO")
