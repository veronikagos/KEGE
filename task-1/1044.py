from itertools import permutations

graph = 'DA AC CB BH HD HF FE EG GA GC'.split()
matrix = '258 17 56 68 138 347 26 145'.split()
print(*range(1,9))
for line in permutations('ABCDEFHG'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)