import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('sample.csv')
df = df.drop(columns=['rain'])
df['timestamp'] = pd.to_datetime(df['timestamp'])

df = df.sort_values('timestamp')
plt.plot(df['timestamp'], df['cpu_temperature'], label='CPU Temperatura', color='red')
plt.plot(df['timestamp'], df['weather_temperature'], label='Spoljna Temperatura', color='blue')
plt.show()
