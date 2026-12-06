from itertools import product

alph = sorted('бмюрн')
for pos,val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and val[0] not in 'м' and val.count('р') >= 2 and val.count('ю') == 0:
        print(pos,val)