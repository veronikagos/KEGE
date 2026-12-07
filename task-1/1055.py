from itertools import permutations

graph = 'CH HA AD DF FB BC HE EB EA GD GF'.split()
matrix = '567 38 248 367 168 145 14 235'.split()
print(*range(1, 9))
for line in permutations('HADFGBCE'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
print(5 + 8)