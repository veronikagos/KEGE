from itertools import permutations

alph = 'сортировка'
ans = 0
for val in set(permutations(alph)):
    val = ''.join(val)
    for i in 'сртвк':
        val = val.replace(i, '*')
    for i in 'оиа':
        val = val.replace(i, '!')
    if '***' not in val and '!!!' not in val:
        ans += 1
        print(val)
print(ans)