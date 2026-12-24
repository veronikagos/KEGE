from itertools import *

graph = 'АБ БД ДК КЕ ЕГ ГВ ВБ ВД ДЕ ЕВ'.split()
matrix = '27 1567 67 5 246 2357 1236'.split()
print(* range(1,8))
for line in permutations('АБВГДКЕ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)