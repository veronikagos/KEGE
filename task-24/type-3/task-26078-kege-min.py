with open(r'../task-files/24_26078.txt') as file:
    data = file.readline()

# data = '*W**W***W******W****W*****W*W*W**'
#2W -> 1
#90W -> 89
ans = 10**10
data = data.split('W')
for i in range(1, len(data) - 1 - 1):
    line = 'W' + 'W'.join(data[i:i + 2]) + 'W'
    if line.count('2025') >= 110:
        ans = min(ans, len(line))
print(ans)