from math import ceil, log2
n = 10 + 27
i = ceil(log2(n))
for l in range(1,10000):
    I = ceil(i * l / 8)
    if I * 3548 > 12 * 2 ** 10:
        print(l)
        break