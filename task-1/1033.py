from itertools import permutations

graph = 'dg ga af fh hc cb bd de eb eh gf'.split()
matrix = '234 157 147 138 268 58 23 456'.split()
print(*range(1,9))
for line in permutations('bdgafhce'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
print(4 + 7)