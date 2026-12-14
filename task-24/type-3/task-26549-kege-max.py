with open(r'../task-files/24_26549.txt') as file:
    data = file.readline()

data = data.split('2025')
ans = 0
for i in range(len(data) - 49):
    line = '2025'.join(data[i:i+50]) + '2025'
    if line.count('Y') >= 140:
        ans = max(ans, len(line) + 3)
print(ans)