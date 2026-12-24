from itertools import combinations

def f(x):
    p = 12 <= x <= 26
    q = 30 <= x <= 53
    a = a1 <= x <= a2
    return (a <= p) or q

# Ручная сортировка
line_a = [12, 26, 30, 53]
line_x = [12.1, 26.1, 30.1]

# Автоматическая сортировка
line_a = sorted([12, 30, 26, 53])
line_x = [i + .1 for i in line_a]

ans = []
for a1, a2 in combinations(line_a, 2):
    # Если просят истину
    if all(f(x) for x in line_x):
       ans.append(a2 - a1)

    # Если просят ложь
    if all(not f(x) for x in line_x):
        ans.append(a2 - a1)
print(max(ans))
