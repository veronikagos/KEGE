from re import *
from string import ascii_uppercase, printable
with open(r'..\task-files\24_23381.txt') as file:
    data = file.readline()

# ans = 0
# for i in ascii_uppercase:
#     pattern = rf'[02468]{i}+[02468]'
#     matches = [math.group() for math in finditer(pattern, data)]
#     ans = max(ans, len(max(matches, key=len)))
#
# print(ans)


# cnt = ans =  0
# flag = True
# for i in range(len(data) - 1):
#     if data[i] in printable[:10:2]:
#         cnt = 2
#         flag = True
#     elif data[i + 1] in printable[:10:2]:
#         cnt += 1
#         if flag: ans = max(ans, cnt)
#     elif data[i] == data[i + 1]:
#         cnt += 1
#     else:
#         flag = False
# print(ans)

# data = '***0**82***4**6***'
for i in printable[:10:2]:
    data = data.replace(i, '* *')

data = data.split()

ans = 0
for line in data:
    if line[0] == '*' and line[-1] == '*':
        if len(set(line[1:-1] )) == 1:
            if line[1] in ascii_uppercase:
                ans = max(ans, len(line))
print(ans)

