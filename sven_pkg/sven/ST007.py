from sven_pkg.sven.sven_figure_settings import sven_figure_settings
import os
import pandas as pd
import matplotlib.pyplot as plt

sven_figure_settings()

directory = 'X:\\alex_yves\Experiments\Sven Thumann\ST007 Influence of Etching\ST007.xlsx'
sheet_names = 'Etched','Not Etched'
plt.figure()
#for s in range(1, 9):
xls = pd.ExcelFile(directory)
df1 = pd.read_excel(xls, 'Etched')
df2 = pd.read_excel(xls, 'Not Etched')
std1 = df1['Std.Dev.']
plt.errorbar(df1['Python Nr.'], df1['Mean'], yerr=std1, label = 'Etched')
std2 = df2['Std.Dev.']
plt.errorbar(df2['Python Nr.'], df2['Mean'], yerr=std2, label= 'Not Etched')
#plt.xlabel('Electrode')
plt.ylabel('Charge (mQ)')
plt.tick_params(axis='x',labelbottom=False)
plt.yticks([0,3,6,9,12,15])

plt.legend()
plt.show()
