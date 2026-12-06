from itertools import permutations

alph = 'парижанка'
ans = 0
for val in set(permutations(alph)):
    val = ''.join(val)
    for i in 'аи':
        val = val.replace(i, '*')
    if val.count('**') == 1 and '***' not in val:
        ans += 1
        print(val)
print(ans)