from string import printable

def convert(num,sys):
    res = ''
    while num:
        res = printable[num % sys] + res
        num //= sys
    return res if res else '0'

ans = []
for n in range(1,10000):
    r = convert(n, 9)
    if r[0] == '7':
        r = r.replace('6', '*')
        r = r.replace('3', '6')
        r = r.replace('*', '3')
        r = '34' + r
    else:
        r = '3' + r[1:] + '45'
    r = int(r,9)
    if r < 2876:
        ans.append([r,n])
print(max(ans))