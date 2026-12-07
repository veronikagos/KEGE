for x in range(1, 27001):
    ans = 0
    num = 3*27**9 + 2*27**6 + 27**3 - x
    while num:
        if num % 27 == 0:
            ans += 1
        num //= 27
    if ans == 6:
        print(x)
        break