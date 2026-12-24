from itertools import combinations

def f(x):
    p = 12 <= x <= 26
    q = 30 <= x <= 53
    a = a1 <= x <= a2
    return (a <= p) or q

line_a = [12, 26, 30, 53]
line_x = [12.1, 26.1, 30.1]

ans = []
for a1, a2 in combinations(line_a, 2):
    if all(f(x) for x in line_x):
       ans.append(a2 - a1)
print(max(ans))
