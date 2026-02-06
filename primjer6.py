'''import psutil
import time
from datetime import datetime
import csv
filename = 'cpu_data.csv'
temps = psutil.sensors_temperatures()

now=datetime.now().strftime('%Y-%m-%d %H:%M:%S')


with open(filename, mode='a', newline='') as file:
    writer=csv.writer(file)
    writer.writerow([now, temps['coretemp'][0].current])

time.sleep(5)

import wmi
from datetime import datetime
import csv

w = wmi.WMI(namespace="root\\wmi")
filename = 'cpu_data.csv'
now=datetime.now().strftime('%Y-%m-%d %H:%M:%S')

temperature_info = w.MSAcpi_ThermalZoneTemperature()[0]
temp = (temperature_info.CurrentTemperature / 10.0) - 273

with open(filename, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([now, temp])
time.sleep(5)'''

