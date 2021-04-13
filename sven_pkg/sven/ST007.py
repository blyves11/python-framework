from sven_pkg.sven.sven_figure_settings import sven_figure_settings
import os
import pandas as pd
import matplotlib.pyplot as plt

sven_figure_settings()

directory = r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST007 Influence of Etching\ST007.xlsx'
sheet_names = 'Etched','Not Etched'
fig,ax = plt.subplots()
#for s in range(1, 9):
xls = pd.ExcelFile(directory)
df1 = pd.read_excel(xls, 'Etched')
df2 = pd.read_excel(xls, 'Not Etched')
#std1 = df1['Std.Dev.']
#ax1.errorbar(df1['Python Nr.'], df1['Mean'], marker = "o", markersize = 1, yerr=std1, label = 'Etched')
#std2 = df2['Std.Dev.']
#ax1.errorbar(df2['Python Nr.'], df2['Mean'], marker = "o", markersize = 1, yerr=std2, label= 'Not Etched')
#plt.xlabel('Electrode')
data = [df1['Charge (mQ)'], df2['Charge (mQ)']]
print(data)
ax.boxplot(data)
ax.set_ylabel('Charge (mC)')
x = [1,2]
x_labels = ["Etched", "Unetched"]
ax.set_xticks(x)
ax.set_xticklabels(x_labels)
#ax1.set_xticks(labelbottom=False)
ax.set_yticks([0,3,6,9,12,15,18])
#handles, labels = ax1.get_legend_handles_labels()
#handles = [h[0] for h in handles]
#ax1.legend(handles, labels, loc='upper right')


plt.show()
