from string import printable
with open(r'../task-files/24_26077.txt') as file:
    data = file.readline()

data = data.replace('G', ' G')
for i in printable[1:10:2]:
    data = data.replace(i, '*')
data = data.split()
ans = 0
for line in data:
    cnt = line.count('*')
    if cnt == 45:
        ans = max(ans, len(line))
    elif cnt > 45:
        while cnt > 45:
            if line[ -1] == '*':
                cnt -= 1
            line = line[:-1]
        ans = max(ans, len(line))
print(ans)
