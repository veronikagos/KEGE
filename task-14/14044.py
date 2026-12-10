from string import printable
for x in range(0,29):
    num_1 = int(f'463{printable[x]}7921', 29)
    num_2 = int(f'8241{printable[x]}153', 29)
    num = num_1 + num_2
    if num % 28 == 0:
        print(num // 28)