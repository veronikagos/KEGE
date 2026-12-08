from itertools import permutations

graph = 'BE EG GH HC CD DF FB BA GA CA DA'.split()
matrix = '36 478 178 258 46 158 23 2346'.split()
print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
# 57