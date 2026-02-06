import numpy as np

def mse(stvarno, procijenjeno):
    n=len(stvarno)
    suma=0
    for i in range(n):
        razlika = stvarno[i] - procijenjeno[i]
        suma += razlika ** 2
    return suma/n

x=[1,2,3,4,5]
y=[2.3,3.1,3.9,4.7,5.5]

koef = np.polyfit(x, y, 1)

poly_func = np.poly1d(koef)
y_calc_regresija = poly_func(x)
mse_regresija = mse(y, y_calc_regresija)


def linearna_interpolacija(x1, y1, x2, y2, xi):
    return y1 + (y2 - y1) * ((xi - x1) / (x2 - x1))

y_calc_interp = [linearna_interpolacija(x[0], y[0], x[4], y[4], xi) for xi in x]
mse_interp = mse(y, y_calc_interp)

aps_greska_mse = abs(mse_regresija - mse_interp)
rel_greska_mse = aps_greska_mse / mse_regresija if mse_regresija != 0 else 0

print(aps_greska_mse)
print(rel_greska_mse)
#izaberi 2 tacke od ovih 5 tacaka u kodu i napravi linearnu interpolaciju, zatim izracunaj mse i uporedi sa mse-om svih 5 tacaka, tj. ispis aps i rel gresku