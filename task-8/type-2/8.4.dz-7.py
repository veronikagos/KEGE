from itertools import product

alph_1 = 'конец'
ans_1 = 0
for val in product(alph_1, repeat=5):
    val = ''.join(val)
    if 'е' in val or 'ц' in val:
        ans_1 += 1
        print(val)
alph_2 = 'дракон'
ans_2 = 0
for val in product(alph_2, repeat=5):
    val = ''.join(val)
    if 'д' in val or 'р' in val or 'а' in val:
        ans_2 += 1
        print(val)
print(ans_1 + ans_2)
