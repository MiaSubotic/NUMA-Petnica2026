import math

x=1.2
h=1

for i in range(-1, 19):
    h /= 10
    res = (math.sin(x+h) - math.sin(x))/(h)
    print(math.cos(1.2)-res)