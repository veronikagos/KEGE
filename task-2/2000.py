print("x y z w")
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                f = (x or y) and (not(y == z)) and (not w)
                # Когда f по таблице истинно
                if f:
                    print(x, y, z, w)

                # Когда f по таблице ложно
                if not f:
                    print(x, y, z, w)

                # Когда f по таблице то истинно, то ложно
                print(x, y, z, w)