from itertools import combinations

def f(x):
    p = 12 <= x <= 28
    q = 15 <= x <= 30
    a = a1 <= x <= a2
    return (p <= a) and (not q or a)

line_a = [12, 15, 28, 30]
line_x = [12.1, 15.1, 28.1]
ans = []
for a1, a2 in combinations(line_a, 2):
    if all(f(x) for x in line_x):
        ans.append(a2 - a1)
print(min(ans))