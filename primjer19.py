import numpy as np

def f(x):
    return x * np.sin(x) + np.exp(-0.5 * x)

a = 0
b = 4
n = 10
dx = (b - a) / n

x_desno = np.linspace(a + dx, b, n)

integral_desno = np.sum(f(x_desno) * dx)

print(integral_desno)