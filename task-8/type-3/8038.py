from string import printable
from itertools import product

cnt = 0
for val in product(printable[:10], repeat=4):
    val = ''.join(val)
    if val[0] != '0' and len(set(val)) == 4:
        for i in printable[:10:2]:
            val = val.replace(i, '*')
        for i in printable[1:10:2]:
            val = val.replace(i, '!')
        if '**' not in val and '!!' not in val:
            cnt += 1
print(cnt)