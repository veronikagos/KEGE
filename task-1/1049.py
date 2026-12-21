from itertools import *

graph = 'BA AH HF FE EG GB BC CG CD DF'.split()
matrix = '47 458 67 125 246 35 138 27'.split()
print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)