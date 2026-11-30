from itertools import product

ans_5 = 0
ans_6 = 0
ans_7 = 0
alph = sorted('берск')
for pos_5, val_5 in enumerate(product(alph, repeat=5), start=1):
    val_5 = ''.join(val_5)
    ans_5 = max(ans_5, pos_5)
for pos_6, val_6 in enumerate(product(alph, repeat=6), start=1):
    val_6 = ''.join(val_6)
    ans_5 = max(ans_6, pos_6)
for pos_7,val_7 in enumerate(product(alph, repeat=7), start=1):
    val_7 = ''.join(val_7)
    ans_7 = max(ans_7, pos_7)

print(ans_5 + ans_6 + ans_7)