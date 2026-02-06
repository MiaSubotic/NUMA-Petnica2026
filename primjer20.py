import numpy as np

def f(x):
    return x * np.sin(x) + np.exp(-0.5 * x)

def trapezoidal_approximation(a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)

    area = (dx / 2) * (y[0] + 2 * np.sum(y[1:-1]) + y[-1])
    return area

a = 0
b = 4
n = 10

approx_area_trapez = trapezoidal_approximation(a, b, n)
print(approx_area_trapez)
