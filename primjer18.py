import numpy as np

def f(x):
    return x * np.sin(x) + np.exp(-0.5 * x)


def left_rectangle(a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b - dx, n)
    area = np.sum(f(x) * dx)
    return area

a = 0
b = 4
n = 10

approx_area = left_rectangle(a, b, n)
print("Left rectangle approximation area:", approx_area)
