from itertools import permutations

alph = 'росомаха'
ans = 0
for val in set(permutations(alph, r=8)):
    val = ''.join(val)
    for i in 'оа':
        val = val.replace(i, '*')
    for i in 'рсмх':
        val = val.replace(i, '!')
    if '**' not in val and '!!' not in val:
        ans += 1
print(ans)