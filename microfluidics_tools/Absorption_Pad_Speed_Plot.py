import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_paths = [
    r'C:\Python_Data\Absorption_Pad_Data\Sample_7.xlsx',
    r'C:\Python_Data\Absorption_Pad_Data\Sample_8.xlsx',
    r'C:\Python_Data\Absorption_Pad_Data\Sample_9.xlsx',
    r'C:\Python_Data\Absorption_Pad_Data\Sample_10.xlsx'
]

data_frames = []

for file_path in file_paths:
    df = pd.read_excel(file_path)
    data_frames.append(df)

data = pd.concat(data_frames)

fig, ax = plt.subplots()

for i in range(len(data_frames)):
    plt.plot(data_frames[i]['Time [s]'], data_frames[i]['Area [mm^2]'], label=f'Sample {i+7}')

average_curve = pd.concat(data_frames).groupby('Time [s]')['Area [mm^2]'].mean()
plt.plot(average_curve.index, average_curve.values, label='Average', linewidth=2, color='black')

plt.title('Absorption Pad Speed')
plt.xlabel('Time [s]')
plt.ylabel('Area [mm^2]')
plt.legend()

plt.show()