t = int(input())

for _ in range(t):
    a, b = map(int, input().split())
    x, y = min(a, b), max(a, b)

    can_cut_x = (x % 2 == 0) and (y != x // 2)
    can_cut_y = (y % 2 == 0) and (y != 2 * x)

    print("Yes" if (can_cut_x or can_cut_y) else "No")
