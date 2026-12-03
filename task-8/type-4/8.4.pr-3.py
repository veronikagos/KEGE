from itertools import permutations

alph = 'запись'
ans = 0
for val in set(permutations(alph)):
    val = ''.join(val)
    if val[0] != 'ь':
        for i in 'аи':
            val = val.replace(i, '*')
        if '*ь' not in val:
            ans += 1
print(ans)