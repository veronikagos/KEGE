from itertools import permutations

alph = 'амфибрахий'
ans = 0
for val in set(permutations(alph)):
    val = ''.join(val)
    if val[4:6] == 'бр':
        ans += 1
print(ans)