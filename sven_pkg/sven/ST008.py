from sven_pkg.sven.sven_figure_settings import sven_figure_settings
import os
import pandas as pd
import matplotlib.pyplot as plt

sven_figure_settings()

directory = 'X:\\alex_yves\Experiments\Sven Thumann\ST008.xlsx'

plt.figure()
for s in range(1, 5):
    df = pd.read_excel(directory, sheet_name='Electrode {}'.format(s))
    std = df['Std.Dev.']
    plt.errorbar(df['I2 concentration (mM)'], df['Mean'], yerr=std, label = 'Electrode {}'.format(s), )
    plt.xlabel('I2 Concentration (mM)')
    plt.ylabel('Charge (mQ)')
    plt.yticks([0,5,10,15,20,25])
    plt.xscale("log")
    plt.legend()
plt.show()
