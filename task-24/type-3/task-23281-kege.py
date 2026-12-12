with open(r'../task-files/24_23281.txt') as file:
    data = file.readline()
#
# data = data.split('Y')
#
# ans = 0
# for i in range(len(data) - 80):
#     line = 'Y'.join(data[i:i + 81])
#     if line.count('2025') >= 90:
#         ans = max(ans, len(line))
# print(ans)

#############################################

l = ans = cnt = 0
for r in range(len(data)):
    if data[r] == 'Y':
        cnt += 1
    while cnt == 81:
        if data[l] == 'Y':
            cnt -= 1
        l += 1
    if cnt == 80 and data[l: r + 1].count('2025') >= 90:
        ans = max(ans, r - l + 1)
print(ans)
