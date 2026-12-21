print('x y z w')
for x in 0, 1:
    for y in 0, 1:
        for z in 0, 1:
            for w in 0, 1:
                f = ((z <= x) <= (x == y)) or (not w)
                if not f:
                    print(x, y, z, w)


###############################
from itertools import *

def f(x, y, z, w):
    return ((z <= x) <= (x == y)) or (not w)

for i in product([0, 1], repeat=5):
    table = [
        (i[0], 0, 1, 0),
        (0, i[1], i[2], 0),
        (i[3], 1, 1, i[4])
    ]