from string import printable
from itertools import product

ans = 0
for val in product(printable[:9], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('5') == 1:
        for i in range(len(val) - 1):
            if val[i] == val[i + 1]:
                break
        else:
            ans += 1
            print(val)
print(ans)