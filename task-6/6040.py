from turtle import *
screensize(1000,1000)
tracer(0)
m = 10
lt(90)
for i in range(2):
    fd(1 * m)
    lt(270)
    fd(16 * m)
    rt(90)
up()
bk(4 * m)
rt(90)
fd(10 * m)
lt(90)
down()
for i in range(2):
    fd(17 * m)
    rt(90)
    fd(7 * m)
    rt(90)

for x in range(0, 18):
    for y in range(-4,14):
        teleport(x * m, y * m)
        dot( 3, 'red')

print(1 * 16 + 17 * 7 - 1 * 6)
update()
done()