from string import printable

for x in printable[1:35]:
    num_1 = int(f'6{x}QR{x}', 35)
    num_2 = int(f'{x}59SH', 35)
    num_3 = int(f'PH{x}69YW', 35)
    num = num_1 + num_2 + num_3
    digit = int(max(str(num), key= lambda x: (str(num).count(x), int(x))))
    if num % digit ** 2 == 0:
        print(num // digit ** 2)