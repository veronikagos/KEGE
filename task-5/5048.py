ans = []
for n in range(1, 100000):
    r = f'{n:b}'
    r += str(r.count('1') % 2)
    r += str(r.count('1') % 2)
    r = int(r, 2)
    if n in (12, 7):
        print(n, r)
    if r > 253:
        ans += [n]
print(min(ans))