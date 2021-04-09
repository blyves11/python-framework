from sven_pkg.sven.sven_figure_settings import sven_figure_settings
import pandas as pd
import matplotlib.pyplot as plt

sven_figure_settings()

directory = r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST008 Iodine\ST008new.xlsx'

fig = plt.figure()
ax1 = fig.add_subplot(1, 1, 1)
for s in range(1, 5):
    df = pd.read_excel(directory, sheet_name='Electrode {}'.format(s))
    std = df['Std.Dev.']
    ax1.errorbar(df['I2 concentration (mM)'], df['Mean'], marker = "o", markersize = 0.5, yerr=std, label = 'Electrode {}'.format(s))
    ax1.set_xlabel('I2 Concentration (mM)')
    ax1.set_ylabel('Charge (mC)')
    ax1.set_yticks([0,5,10,15,20,25])
    ax1.set_xscale("log")
    ax1.set_xticks([10**-1,10**0,10**1])
    handles, labels = ax1.get_legend_handles_labels()
    # remove the errorbars
    handles = [h[0] for h in handles]
    # use them in the legend
    ax1.legend(handles, labels, loc='lower right')
plt.show()
