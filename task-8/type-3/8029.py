from string import printable
from itertools import product

ans = 0
cnt = 0
for val in product(printable[:15], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('8') == 1 and sum(val.count(i) for i in printable[10:15]) >= 2:
        cnt += 1
        # for i in range(len(val)):
        #     if val[i] in printable[9:15]:
        #         cnt += 1
        # if cnt < 2:
        #    continue
        # else:
        #     ans += 1
print(cnt)