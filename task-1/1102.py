from itertools import permutations

graph = 'АГ БД ВЕ ГД ДЕ ДК ДЛ КЛ'.split()
matrix = '2 13578 28 7 26 5 24 23'.split()
print(*range(1,9))
for line in permutations('АБВГДЕКЛ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
# 32