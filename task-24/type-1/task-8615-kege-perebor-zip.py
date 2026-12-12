from itertools import product
with open(r'../task-files/24_8615.txt') as file:
    data = file.readline()

combs = list(product('ABCDEF', repeat=3))
ans = 0
cnt = 2
for i in zip(data, data[1:], data[2:]):
    if i in combs:
        cnt = 2
    else:
        cnt += 1
        ans = max(ans, cnt)
print(ans)