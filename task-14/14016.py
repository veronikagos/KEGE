from string import printable

for x in range(0, 15):
    num_1 = int(f'97968{printable[x]}13', 15)
    num_2 = int(f'7{printable[x]}213', 15)
    num = num_1 + num_2
    if num % 14 == 0:
        print(num // 14)
        break