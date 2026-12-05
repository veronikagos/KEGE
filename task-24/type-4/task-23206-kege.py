from string import printable
# from re import *

with open(r'..\task-files\24_23206.txt') as file:
    data = file.readline()
#
# pattern = r'[02468]([^02468S]*S){35}[^02468S]*'
# matches = [math.group() for math in finditer(pattern, data)]
#
# print(len(max(matches, key=len)))

# data = '4***S****SS6****SS**S*S*'

# for i in printable[:10:2]:
#     data = data.replace(i,' *')
#
# ans = 0
# data = data.split()
# for i in data:
#     if i[0] != '*':
#         continue
#     cnt_S = i.count('S')
#     len_i = len(i)
#
#     while cnt_S > 35:
#         if i[-1] == 'S':
#             cnt_S -= 1
#         len_i -= 1
#         i = i[:-1]
#
#     if cnt_S == 35:
#         ans = max(ans, len_i)
#
# print(ans)

cnt = ans = cnt_S = 0
for i in data:
    if i in printable[:10:2]:
        cnt_S = cnt = 0
    elif i == 'S':
        cnt_S += 1
    cnt += 1
    if cnt_S == 35:
        ans = max(ans, cnt)
print(ans)