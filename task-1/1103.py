from itertools import permutations

graph = 'CA AB BE EH HC CF FD DA DB DG GE GH'.split()
matrix = '2347 16 158 157 348 278 146 356'.split()
print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
# 14