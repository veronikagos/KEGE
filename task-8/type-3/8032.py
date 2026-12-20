from string import printable
from itertools import product

ans = 0
for val in product(printable[:12], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('7') == 1:
        for i in printable[9:12]:
            val = val.replace(i, '*')
        if val.count('*') <= 3:
            ans += 1
            print(val)
print(ans)