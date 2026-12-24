from itertools import combinations

def f(x):
    p = 15 <= x <= 33
    q = 35 <= x <= 48
    a = a1 <= x <= a2
    return (a and not q) <= (p or q)

line_a = [15, 33, 35, 48]
line_x = [15.1, 33.1, 35.1]
ans = []
for a1, a2 in combinations(line_a, 2):
    if all(f(x) for x in line_x):
        ans.append(a2 - a1)
print(max(ans))