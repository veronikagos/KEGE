from itertools import product

alph = sorted('цветок')
ans = 0
for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0 and 'в' not in val and 'к' not in val and 'е' not in val and val.count('т') == 2 and val.count('ц') == 1:
        ans += 1
        print(pos, val)
print(ans)