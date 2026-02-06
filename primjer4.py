import math
import matplotlib.pyplot as plt
def interpolacija(x1,y1,x2,y2,x):
    return y1 + (y2-y1)*((x-x1)/(x2-x1))

x1=5
y1=math.sqrt(5)
x2=6
y2=math.sqrt(6)
x=5.5
y=interpolacija(x1,y1,x2,y2,x)
plt.plot([x1,y1], [x2,y2])
plt.show()
#print(interpolacija(x1,y1,x2,y2,x))