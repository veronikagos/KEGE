from itertools import combinations

def f(x):
    p = 10 <= x <= 45
    q = 35 <= x <= 78
    a = a1 <= x <= a2
    return ((not p) <= q ) and not a

line_a = [10, 35, 45, 78]
line_x = [10.1, 35.1, 45.1]

ans = []
for a1, a2 in combinations(line_a, 2):
    if all(not f(x) for x in line_x):
        ans.append(a2 - a1)
print(min(ans))