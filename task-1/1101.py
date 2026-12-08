from itertools import permutations

graph = 'АБ БК КЕ КА ЕД ДГ ГА ГВ ВЛ ЛМ МЕ МВ'.split()
matrix = '26 156 578 59 234 129 38 379 468'.split()
print(*range(1,10))
for line in permutations('АБВГДЕКЛМ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
# 35