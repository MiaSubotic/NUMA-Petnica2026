import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def njutnova_interpolacija(x, y, x_new):
    n = len(x)
    f = np.zeros((n, n))
    f[:, 0] = y

    for j in range(1, n):
        for i in range(n - j):
            f[i][j] = (f[i + 1][j - 1] - f[i][j - 1]) / (x[i + j] - x[i])

    koeficijenti = f[0, :]
    rezultat = koeficijenti[-1]
    for i in range(n-2, -1, -1):
        rezultat = koeficijenti[i]+((x_new)-x[i])*rezultat
    return rezultat

    
x = np.array([-1., 0., 1., 2.])
y = np.array([1., 1., 0., -2.])

x_new = 0.9
y_new = njutnova_interpolacija(x, y, x_new)
print(f"Interpolated value at {x_new} is {y_new}")