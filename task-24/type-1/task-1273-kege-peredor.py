with open(r'../task-files/24_1273.txt') as file:
    data = file.readline()

cnt = 2
ans = 0
for i in range(len(data) - 2):
    if data[i : i + 3] == 'XYZ':
        cnt = 2
    else:
        cnt += 1
        ans = max(ans, cnt)
print(ans)