from string import printable
with open(r'../task-files/24_26077.txt') as file:
    data = file.readline()

data = data.replace('G', ' G')
for i in printable[1:10:2]:
    data = data.replace(i, '*')
data = data.split()
ans = 0
for line in data:
    if line.count('*') == 45:
        ans = max(ans, len(line))
print(ans)
