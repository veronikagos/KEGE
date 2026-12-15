from itertools import permutations

graph = 'EA AH HB BF FG GE ED DG CA CH CF'.split()
matrix = '247 148 467 123 68 358 13 256'.split()
print(*range(1, 9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)