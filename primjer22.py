import numpy as np

def left_rectangle(f, a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b, n + 1)
    return dx * np.sum(f(x[:-1]))

def right_rectangle(f, a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b, n + 1)
    return dx * np.sum(f(x[1:]))

def trapezoid(f, a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b, n + 1)
    return dx * (0.5 * f(x[0]) + np.sum(f(x[1:-1])) + 0.5 * f(x[-1]))

def midpoint(f, a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b, n + 1)
    mid = (x[:-1] + x[1:]) / 2
    return dx * np.sum(f(mid))

def f1(x):
    return x**2 + 1

def f2(x):
    return np.sin(3 * x) + 2

def f3(x):
    return 1 + 0.3 * np.cos(x)

def f4(x):
    return x**3 + 1

def f5(x):
    return x * np.sin(x) + x + 1

a = 0
b = 4
n = 10

functions = [f1, f2, f3, f4, f5]
function_names = ["f(x)=x²+1", "f(x)=sin(3x)+2", "f(x)=1+0.3cos(x)", "f(x)=x³+1", "f(x)=xsin(x)+x+1"]

for func, name in zip(functions, function_names):
    print(f"{name}, x=[0,4]:")
    left = left_rectangle(func, a, b, n)
    right = right_rectangle(func, a, b, n)
    mid = midpoint(func, a, b, n)
    trap = trapezoid(func, a, b, n)
    print(f"Left Rectangle: {left}")
    print(f"Right Rectangle: {right}")
    print(f"Midpoint: {mid}")
    print(f"Trapezoid: {trap}")
    print(f"|Left - Right|: {abs(left - right)}")
    print(f"|Left - Midpoint|: {abs(left - mid)}")
    print(f"|Left - Trapezoid|: {abs(left - trap)}")
    print()