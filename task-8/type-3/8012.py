from string import printable
from itertools import product

ans = 0
for val in product(printable[:7], repeat=5):
    val = ''.join(val)
    cnt_2 = 0
    cnt_1 = 0
    if val[0] != '0' and val.count('6') == 1:
        for i in range(5):
            if int(val[i]) % 2 == 0:
                cnt_2 += int(val[i])
            else:
                cnt_1 += int(val[i])
        if cnt_2 < cnt_1:
            ans += 1
            print(val, cnt_2, cnt_1)
print(ans)
