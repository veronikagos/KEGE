with open(r'../task-files/24_1273.txt') as file:
    data = file.readline()

cnt = 2
ans = 0
for i in zip(data, data[1:], data[2:]):
    if ''.join(i) == 'XYZ':
        cnt = 2
    else:
        cnt += 1
        ans = max(ans, cnt)
print(ans)