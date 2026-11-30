for p in range(30,37):
    for s in range(10,35):
        num_1 = int('R4', p-1)
        num_2 = int('B0', s+2)
        num_3 = int('T3NK4',p)
        num = num_1 + num_2 + num_3
        if num == 235_933_99:
            print(p, s, p*s)