from itertools import permutations

alph = 'кидала'
ans = 0
for val in set(permutations(alph, r=5)):
    val = ''.join(val)
    if 'аа' not in val:
        ans += 1
        print(val)
print(ans)