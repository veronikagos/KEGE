from itertools import permutations

graph = 'АВ ВЕ ЕК КД ДБ БА ГД ГК ГЕ БВ'.split()
matrix = '457 346 24 123 167 257 156'.split()
print(*range(1,8))
for line in permutations('АБВГДЕК'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)