from string import printable
from itertools import product

cnt = 0
for val in product(printable[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        for i in range(len(val) - 1):
            if val[i] == val[i + 1]:
                break
        else:
            cnt += 1
print(cnt)