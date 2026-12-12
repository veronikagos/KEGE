with open(r'../task-files/24_5139.txt') as file:
    data = file.readline()

ans = cnt = i = 0
len_data = len(data) - 2
while i < len_data:
    if data[i] in 'BCDF' and data[i + 1] in 'AEU' and data[i + 2] in 'BCDF':
        cnt += 1
        i += 3
    else:
        cnt = 0
        i += 1
    ans = max(ans, cnt)
print(ans)

###########################################

for i in 'AEU': data  = data.replace(i, '*')
for i in 'BCDF': data = data.replace(i, '!')
data = data.replace('!*!', '#')
for i in '*!':
    data = data.replace(i, ' ')
data = data.split()
print(len(max(data, key=len)))
