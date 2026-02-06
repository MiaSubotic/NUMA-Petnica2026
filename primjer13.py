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

df = pd.read_csv('cpu_log.csv')
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df = df.sort_values(by='Timestamp')

x_numeric = (df['Timestamp'] - df['Timestamp'].min()).dt.total_seconds().values
y_values = df['Temperature_Celsius'].values

rezultati = []

for i in range(1, len(y_values) - 1):
    x1, y1 = x_numeric[i - 1], y_values[i - 1]
    x2, y2 = x_numeric[i + 1], y_values[i + 1]
    x = x_numeric[i]
    stvarno = y_values[i]

    lin_pred = linearna_interpolacija(x1, y1, x2, y2, x)
    lin_aps, lin_rel = izracunaj_greske(stvarno, lin_pred)

    log_pred = log_linearna_interpolacija(x1, y1, x2, y2, x)
    log_aps, log_rel = izracunaj_greske(stvarno, log_pred)
    rezultati.append((x, stvarno, lin_aps, lin_rel, log_aps, log_rel))

df_err = pd.DataFrame(rezultati)
print(df_err.to_string(index=False, header=["Timestamp", "Stvarno", "Lin Apsolutna", "Lin Relativna", "Log-Lin Apsolutna", "Log-Lin Relativna"]))