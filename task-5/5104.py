ans = []
for n in range(1,10000):
    r = f'{n:b}'
    if n % 3 == 0:
        r += r[-3:]
    else:
       r += f'{(n % 3 + 1) * 3:b}'
    r = int(r, 2)
    if n in (12, 4):
        print(n, r)
    if r <= 416:
        ans += [r]
print(max(ans))
