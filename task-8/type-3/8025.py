from string import printable
from itertools import product

ans = 0
for val in product(printable[:7], repeat=7):
    val = ''.join(val)
    if val[0] != '0':
        for i in printable[:7:2]:
            val = val.replace(i, '*')
        if val.count('*') == 2:
            ans += 1
            print(val)
print(ans)