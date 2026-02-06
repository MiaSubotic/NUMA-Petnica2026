import pandas as pd
import matplotlib.pyplot as plt
import math
import numpy as np

df = pd.read_csv("finance.csv")              
df["Date"] = pd.to_datetime(df["Date"])            
df["Amount"] = df["Amount"]                       
df = df[["Date", "Amount"]]
df = df.sort_values("Date")

x = list(range(len(df)))
A = df["Amount"].tolist()
x_new = np.linspace(0, len(df)-1, 100).tolist()
dates_new = pd.date_range(start=df["Date"].iloc[0], end=df["Date"].iloc[-1], periods=100)

def linear_interpolate(x_new, x_old, y_old):
    result = []
    j = 0
    for xi in x_new:
        while j < len(x_old) - 2 and xi > x_old[j + 1]:
            j += 1
        x0, x1 = x_old[j], x_old[j + 1]
        y0, y1 = y_old[j], y_old[j + 1]
        yi = y0 + (y1 - y0) * (xi - x0) / (x1 - x0)
        result.append(yi)
    return result

def loglinear_interpolate(xnew, xold, yold):
    result = []
    ylog = [math.log(v) for v in yold]
    for xi in xnew:
        j = 0 
        while j < len(xold) - 2 and xi > xold[j + 1]:
            j += 1
        x0, x1 = xold[j], xold[j + 1]
        y0, y1 = ylog[j], ylog[j + 1]
        yi = y0 + (y1 - y0) * (xi - x0) / (x1 - x0)
        result.append(math.exp(yi))
    return result

A_linear = linear_interpolate(x_new, x, A)
A_loglinear = loglinear_interpolate(x_new, x, A)

plt.figure(figsize=(12, 6))
plt.scatter(df["Date"], A, color="black", label="Originalni podaci", s=20)
plt.plot(dates_new, A_loglinear, label="Log-linearna interpolacija", color="pink")

plt.xlabel("Date")
plt.ylabel("Amount")
plt.title("Svi finansijski podaci")
plt.legend()
plt.grid(True)
plt.show()