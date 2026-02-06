import math
def log_interpolacija(x1,y1,x2,y2,x):
    return y1 * math.pow((y2/y1), ((math.log(x)-math.log(x1))/(math.log(x2)-math.log(x1))))