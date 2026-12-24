from itertools import combinations

def f(x):
    d = 17 <= x <= 58
    c = 29 <= x <= 80
    a = a1 <= x <= a2
    return d <= ((not c and not a) <= (not d))

line_a = [17, 29, 58, 80]
line_x = [17.1, 29.1, 58.1]
ans = []
for a1, a2 in combinations(line_a, 2):
    if all(f(x) for x in line_x):
        ans.append(a2 - a1)
print(min(ans))