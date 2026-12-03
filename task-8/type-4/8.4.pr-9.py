from itertools import permutations

alph = 'хочу в вуз'
ans = 0
for val in set(permutations(alph)):
    val = ''.join(val)
    if val[0] != 'у' and val[0] != ' ' and val[-1] != ' ' and '  ' not in val and ' у' not in val:
        ans += 1
print(ans - 1) # -1 т.к нужно убрать данную последовательность