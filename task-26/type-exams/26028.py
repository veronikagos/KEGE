with open(r'../task-files/2603.txt') as file:
    n, s = map(int, file.readline().split())
    candidates = []
    for i in file:
        ID, r1, r2, r3, rs = map(int, i.split())
        candidates.append([r1 + r2 + r3, rs, ID])

candidates = sorted(candidates, key=lambda x: (-x[0], -x[1], x[2]))

half = candidates[:s][-1][0]
ID_pass = 0
for candidate in candidates[:s][::-1]:
    if candidate[0] != half:
        ID_pass = candidate[2]
        break
cnt = 0
for candidate in candidates:
    if candidate[0] == half:
       cnt += 1

print(max(candidates[:s], key=lambda x: (x[0] != half, -x[0], x[2])))
print(ID_pass, cnt)


