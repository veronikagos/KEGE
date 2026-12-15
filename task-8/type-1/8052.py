from itertools import product

alph = sorted('акцент')
for pos, val in enumerate(product(alph, repeat=5), start=1):
    val = ''.join(val)
    if pos % 2 == 0 and val[0] not in 'аек' and val.count('ц') >= 2:
        print(pos, val)