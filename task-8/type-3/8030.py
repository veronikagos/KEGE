from string import printable
from itertools import product

ans = 0
for val in product(printable[:14], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('9') == 1 and val.count('b') + val.count('c') + val.count('d') <= 3:
       ans += 1
       print(val)
print(ans)