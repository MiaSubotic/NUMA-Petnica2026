import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def lagranzova_interpolacija(x, y, x_new):
    n = len(x)
    res=0
    for i in range(n):
        p=1
        for j in range(n):
            if i != j:
                p*=(x_new-x[j])/(x[i]-x[j])
        res+=p*y[i]
    return res

df = pd.read_csv('cpu_log.csv')
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df = df.sort_values(by='Timestamp')

x_original = (df['Timestamp'] - df['Timestamp'].min()).dt.total_seconds().values
y_original = df['Temperature_Celsius'].values

x_plot = np.linspace(min(x_original), max(x_original), 500)
y_plot = [lagranzova_interpolacija(x_original, y_original, xi) for xi in x_plot]

plt.scatter(x_original, y_original, color='red', label='Podaci', s=50)
plt.plot(x_plot, y_plot, label='Lagranzova interpolacija', color='blue')

plt.show()