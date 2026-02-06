import numpy as np

def f(x):
    return x * np.sin(x) + np.exp(-0.5 * x)

def midpoint_rectangle(a, b, n):
    dx = (b - a) / n
    
    x_midpoints = np.linspace(a + dx/2, b - dx/2, n)
    
    area = np.sum(f(x_midpoints) * dx)
    return area

a = 0
b = 4
n = 10

approx_area_mid = midpoint_rectangle(a, b, n)
print(approx_area_mid)