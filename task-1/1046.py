from itertools import *

graph = 'EF FA AD DB BE EC CB CA'.split()
matrix = '36 456 145 236 23 124'.split()
print(*range(1,7))
for line in permutations('ABCDEF'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)