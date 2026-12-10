from itertools import permutations

graph = 'HD DA AC CB BH HF FE EG GA GC'.split()
matrix = '368 34 126 27 67 135 458 17'.split()
print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)