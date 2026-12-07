from itertools import permutations

graph = 'аб бг ге ез зд дв ва бв гд'.split()
matrix = '67 567 456 35 234 123 12'.split()
print(*range(1,8))
for line in permutations('абвгдез'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)