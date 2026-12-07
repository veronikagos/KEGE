from string import printable
for x in range(0,29):
    num_1 = int(f'923{printable[x]}874', 29)
    num_2 = int(f'524{printable[x]}6152', 29)
    num = num_1 + num_2
    if num % 28 == 0:
        print(num // 28)