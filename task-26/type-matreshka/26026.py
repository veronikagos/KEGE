with open (r'../task-files/2607.txt') as file:
    n = int(file.readline())
    diams = [int(i) for i in file]

diams = sorted(diams, reverse=True)
cnt = 1
last = diams[0]
for i in diams:
    if last - i >= 4:
        cnt += 1
        last = i
print(cnt, last)

