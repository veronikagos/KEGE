with open(r'../task-files/24_26078.txt') as file:
    data = file.readline()

# data = '*W**W***W******W****W*****W*W*W**'
#2W -> 1
#90W -> 89
ans = 10 ** 10
data = data.split('W')
for i in range(1, len(data) - 88 - 1):
    line = 'W' + 'W'.join(data[i:i + 89]) + 'W'
    cnt_2025 = line.count('2025')
    if cnt_2025 >= 110:
        ans = min(ans, len(line))
    elif len(line) < ans:
        prev = line[i -1]
        next = line[i + 89]
        if cnt_2025 + prev.count('2025') >= 110:
            cnt_prev_2025 = 110 - cnt_2025
            pos_2025 = [i for i in range(len(prev) - 3) if prev [i:i + 4] == '2025']
            line_prev = prev[pos_2025[-cnt_prev_2025]:]
        if cnt_2025 + next.count('2025') >= 110:
            ...
        if cnt_2025 + prev.count('2025') + next.count('2025') >= 110:
            ...



print(ans)