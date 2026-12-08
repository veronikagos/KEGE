from itertools import permutations
graph = 'BD DG GF FE EA AB BC CD CE DF'.split()
matrix = '245 136 2567 16 137 234 35'.split()
print(*range(1,8))
for line in permutations('ABCDEFG'):
    if all(str(line.index(i) + 1) \
           in matrix[line.index(j)] \
           for i, j in graph):
        print(*line)
# 17
