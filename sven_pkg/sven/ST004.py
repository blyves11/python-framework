import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

path = r'Z:\alex_yves\Experiments\Sven Thumann\ST004 Second Optical Signal\Profile Plots reviewed/'
plt.figure(figsize=(16,8))
colormap = ['red', 'blue', 'green', 'yellow']

for f, file in enumerate(os.listdir(path)):
     if file.startswith('100'):
        plt.subplot(121)
        df2 = pd.read_csv(path + file, delimiter=';')
        print(df2)
        plt.xlabel('Absorption Time (min)')
        plt.ylabel('Pixel Intensity')
        plt.scatter(df2.iloc[:, 2], df2.iloc[:, 3])
        plt.title('Signal Strength of 100nm AuNps')
     if file.startswith('40'):
        plt.subplot(122)
        for i in range(4):
            df = pd.read_excel(path+file, sheet_name=i)
            print(df)
            plt.plot(df.iloc[:, 0], df.iloc[:, 2], color=colormap[i], label='Run_{}_Strip_{}'.format(f, i+1))
            plt.legend()
            plt.xlabel('Distance (pixels)')
            plt.ylabel('Pixel Intensity')
            plt.title('Signal Strength of 40nm AuNPs')

plt.show()

exit()