import numpy as np
import pandas as pd

def mse(stvarno, procijenjeno):
    n=len(stvarno)
    suma=0
    for i in range(n):
        razlika = stvarno[i] - procijenjeno[i]
        suma += razlika ** 2
    return suma/n

df = pd.read_csv('stock_price.csv')
x = df['day'].values
y = df['stock_price'].values

koef = np.polyfit(x, y, 1)
poly_func = np.poly1d(koef)
y_pred_poly = poly_func(x)
mse_poly = mse(y, y_pred_poly)

x1, y1 = x[0], y[0]
x2, y2 = x[-1], y[-1]

y_pred_interp = y1 + (y2 - y1) / (x2 - x1) * (x - x1)
mse_interp = mse(y, y_pred_interp)

aps_razlika_mse = abs(mse_poly - mse_interp)
rel_razlika_mse = (aps_razlika_mse / mse_poly)

print(aps_razlika_mse)
print(rel_razlika_mse)