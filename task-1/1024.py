from itertools import permutations

graph = 'fe ed dg ga ah hf gc cb bf bh'.split()
matrix = '478 38 256 15 34 37 168 127'.split()
print(*range(1,9))
for line in permutations('fedgcbah'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
print(39 + 71)