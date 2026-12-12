with open(r'../task-files/24-391.txt') as file:
    data = file.readline()

data = data.split('ABC')

ans = 10**10
for i in range(1, len(data) - 108 - 1):
    line = 'ABC' + 'ABC'.join(data[i:i + 109]) + 'ABC'
    next_line = data[i + 109]
    j = 0
    while j < len(next_line) and next_line[j] == 'C':
        j += 1
    len_line = len(line) + j + 1
    ans = min(ans, len(line))
print(ans)
