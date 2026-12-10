from itertools import permutations

graph = 'BH HF FD DC CE EA AB AH FG GE GC'.split()
matrix = '567 348 278 27 168 15 134 235'.split()
print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)