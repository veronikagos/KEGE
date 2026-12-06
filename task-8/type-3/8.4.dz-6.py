from string import printable
from itertools import product

ans = 0
for val in product(printable[:2], repeat=16):
    val = ''.join(val)
    if val[0] != '0' and val.count('1') % 3 == 0:
        ans += 1
        print(val)
print(ans)