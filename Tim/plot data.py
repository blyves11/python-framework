##
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

basedir=r"Z:\alex_yves\Experiments_confidential\Tim Wuensch\TW004(prescan plating time)"
##
peaks=[]
for name in range(1,13):
    directory = basedir  +'\\'+ str(name)+ '\\'+"measurement(4).txt"
    df=pd.read_csv(directory,delimiter='\t',usecols={'WE(1).Current (A)','WE(1).Potential (V)'})
    df=df[df['WE(1).Potential (V)']<0.35]
    peaks.append(df['WE(1).Current (A)'].max())
##
prescan_voltages=[1.2,1.2,1.2,1.4,1.4,1.4,1.6,1.6,1.6,1.8,1.8,1.8,2,2,2,1.3,1.3,1.3,1.5,1.5,1.5,]
plating_times=[30,30,30,40,40,40,60,60,60,120,120,120]

plt.figure()
plt.scatter(plating_times,peaks )
plt.title('peak currents in correlation to plating time')
plt.xlabel('plating time in [s]')
plt.ylabel('peak current in [A]')
plt.grid(True,axis='x')
plt.show()

