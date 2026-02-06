import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime


try:
    df = pd.read_csv("cpu_log.csv")
    
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    
    
    vreme_u_sekundama = (df['Timestamp'] - df['Timestamp'].min()).dt.total_seconds().values
    temperature = df['Temperature_Celsius'].values
except Exception as e:
    print(f"Greška pri učitavanju: {e}")
    exit()


def proceni_temperaturu(sekunde_od_pocetka):
    return np.interp(sekunde_od_pocetka, vreme_u_sekundama, temperature)

print(f"Podaci su prikupljani tokom {vreme_u_sekundama[-1]} sekundi.")
uneto = float(input(f"Unesite broj sekundi od početka merenja (0 - {vreme_u_sekundama[-1]}): "))

rezultat = proceni_temperaturu(uneto)
print(f"Procenjena temperatura u {uneto}. sekundi je: {rezultat:.2f}°C")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(vreme_u_sekundama, temperature, label='Stvarni podaci', marker='o', markersize=4)
ax1.plot(uneto, rezultat, 'rx', markersize=10, label='Procenjena tačka', mew=3)
ax1.set_title("Linearna skala (Normalna)")
ax1.set_xlabel("Sekunde od početka")
ax1.set_ylabel("Temperatura (°C)")
ax1.legend()

ax2.plot(vreme_u_sekundama, temperature, color='green')
ax2.set_yscale('log') # Logaritamska osa
ax2.set_title("Logaritamska skala")
ax2.set_xlabel("Sekunde od početka")
ax2.set_ylabel("Log(Temperatura)")

plt.tight_layout()
plt.show()