from itertools import permutations

alph = 'ворота'

ans = 0
for val in set(permutations(alph, r=6)):
    val = ''.join(val)
    for i in 'ао':
        val = val.replace(i, '*')
    if '**' not in val:
        ans += 1
print(ans)