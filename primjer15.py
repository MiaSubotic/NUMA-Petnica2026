import pandas as pd
import numpy as np
import math

def linearna_interpolacija(x1, y1, x2, y2, x):
    return y1 + (y2 - y1) * ((x - x1) / (x2 - x1))

def log_linearna_interpolacija(x1, y1, x2, y2, x):
    log_y1, log_y2 = math.log(y1), math.log(y2)
    log_rezultat = linearna_interpolacija(x1, log_y1, x2, log_y2, x)
    return math.exp(log_rezultat)

def izracunaj_greske(stvarno, procenjeno):
    aps_err = abs(stvarno - procenjeno)
    rel_err = aps_err / abs(stvarno)
    return aps_err, rel_err

df = pd.read_csv('compound2.csv')
df['date'] = pd.to_datetime(df['date'])
x_numeric = df['date'].values.astype(np.int64)
y_values = df['compound_interest'].values

rezultati = []

for i in range(1, len(y_values) - 1):
    x1, y1 = x_numeric[i - 1], y_values[i - 1]
    x_mid, y_real = x_numeric[i], y_values[i]
    x2, y2 = x_numeric[i + 1], y_values[i + 1]

    p_lin = linearna_interpolacija(x1, y1, x2, y2, x_mid)
    p_log = log_linearna_interpolacija(x1, y1, x2, y2, x_mid)
    
    aps_lin, rel_lin = izracunaj_greske(y_real, p_lin)
    aps_log, rel_log = izracunaj_greske(y_real, p_log)
    rezultati.append((x_mid, y_real, aps_lin, rel_lin, aps_log, rel_log))

df_err = pd.DataFrame(rezultati)
print(df_err.to_string(index=False, header=["datum", "Stvarno", "Lin Apsolutna", "Lin Relativna", "Log-Lin Apsolutna", "Log-Lin Relativna"]))
