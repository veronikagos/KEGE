from string import printable
from itertools import permutations

ans = 0
for val in permutations(printable[:10], r=6):
    val = ''.join(val)
    if val[0] != '0' and int(val) % 4 == 0:
        for i in printable[:10:2]:
            val = val.replace(i, '*')
        if '**' not in val:
            ans += 1
print(ans)