print('x y z w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                f = (x <= y) or not(w <= z)
                if not f:
                    print(x, y, z, w)

################################################
from itertools import *

def f(x, y, z, w):
    return (x <= y) or not(w <= z)
table = [
    (1, 0, 0, 1),
    (0, 0, 0, 1),
    (1, 0, 1, 1)
]
for p in permutations('xyzw'):
    if [f(**dict(zip(p, t))) for t in table] == [0, 0, 0]:
        print(*p, sep='')