n = int(input())
uniformes = []

for _ in range(n):
    h, a = map(int, input().split())
    uniformes.append((h, a))

contador = 0

for i in range(n):
    for j in range(n):
        if uniformes[i][0] == uniformes[j][1]:
            contador += 1

print(contador)
