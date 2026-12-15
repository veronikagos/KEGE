from itertools import *

def f(x, y, z, w):
    return((x == (not y)) <= (not(w <= x))) or not z

for x1, x2, x3, x4, x5 in product([0, 1], repeat=5):
    table = [
        (x1, 0, 1, 0),
        (0, x2, x3, 0),
        (x4, 1, 1, x5)
    ]
    if len(set(table)) == len(table):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
                print(*p, sep='')