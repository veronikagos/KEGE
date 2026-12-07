from itertools import product

alph = 'дгиашэ'
ans = 0
for val in product(alph, repeat=5):
    val = ''.join(val)
    if val[0] not in 'иаэ' and val[-1] not in 'дгш':
        ans += 1
        print(val)
print(ans)