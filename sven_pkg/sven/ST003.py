import os
import pandas as pd
import fnmatch
import matplotlib.pyplot as plt

path = r'Z:\alex_yves\Experiments\Sven Thumann\ST003 First Optical Signal\Profile Plots/'


plt.figure(figsize=(16,8))
for file in os.listdir(path):
      df = pd.read_csv(path+file, delimiter=';')
      if file.startswith('100'):
        plt.subplot(121)
        plt.plot(df.iloc[:, 0], df.iloc[:, 1], label='{}'.format(file))
        plt.legend()
      if file.startswith('40'):
        plt.subplot(122)
        plt.plot(df.iloc[:, 0], df.iloc[:, 1], label='{}'.format(file))
        plt.legend()

plt.show()
