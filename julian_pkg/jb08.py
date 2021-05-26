#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 30 14:11:56 2021

@author: juli
"""

import os, sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit
import pandas as pd

import matplotlib as mpl
from cycler import cycler

from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab2 import Autolab_Measurement

# standard_figure_settings()

path_to_measurements = "/Volumes/jbroennim/alex_yves/Experiments_confidential/Julian Brönnimann/JB08(On-DeviceTest)/"

measurement_files = sorted(os.listdir(path_to_measurements))

plt.rcParams["figure.figsize"] = (12,8)

tests = []
for file_name in measurement_files:
    if 'txt' in file_name or 'TXT' in file_name:
        if 'burned' in file_name or 'fail' in file_name:
            continue
        test = pd.read_csv(path_to_measurements + file_name, delimiter = '\t')
        if len(test) > 1000:
            tests.append([test, file_name])
    
n = len(tests)
if n > 10:
    plt.rcParams["axes.prop_cycle"] = plt.cycler("color", plt.cm.tab20(np.linspace(0,1,n)))

    
# Full Plot
    
fig, ax = plt.subplots(1)
# ax2 = ax.twinx()
ax.set_ylabel('WE.Current[mA]')
ax.set_xlabel('Time[ms]')
# ax2.set_ylabel('WE.Potential[mV]')


for test in tests:
    data = test[0]
    # data['WE.Current[nA]'] = data['WE.Current[nA]'].rolling(window = 20).mean()
    filename = test[1]
    if '10k' in filename:
        data['WE.Current[nA]'] = data['WE.Current[nA]']/10000
    elif '1k' in filename:
        data['WE.Current[nA]'] = data['WE.Current[nA]']/1000
    else:
        data['WE.Current[nA]'] = data['WE.Current[nA]']/15000
    x = data['Time[ms]'].values
    y = data['WE.Current[nA]'].values
    ax.plot(x,y, label = filename)
    y2 = data['WE.Potential[mV]'].values
    # ax2.plot(x,y2,label = False, linewidth = 0.1)
ax.legend()
plt.tight_layout()
fig.show()

# Zoomed plot
fig, ax = plt.subplots(1)
ax.set_ylabel('WE.Current[mA]')
ax.set_xlabel('WE.Potential[mV]')

for test in tests:
    data = test[0]
    # data['WE.Current[nA]'] = data['WE.Current[nA]'].rolling(window = 20).mean()
    # Cut the range
    data_cut = data[(data['WE.Potential[mV]'] > -1200 ) & (data['WE.Potential[mV]'] < 300) & (data['Time[ms]'] < 108871) & (data['Time[ms]'] > 85939)].copy(deep = True)
    filename = test[1]
    if '1k' in filename or 'Test08' in filename:
        data_cut.plot(x = 'WE.Potential[mV]', y = 'WE.Current[nA]', ax = ax, label = filename)
    # data.plot(x = 'Time[ms]', y = 'WE.Potential[mV]', ax = ax2, linewidth = 0.1, label = filename, legend = False)
    
plt.tight_layout()
fig.show()



# fig, ax = plt.subplots(1)
# ax.set_ylabel('WE.Potential[mV]')
# ax.set_xlabel('Time[ms]')

# for test in tests:
#     data = test[0]
#     x = data['Time[ms]'].values
#     y = data['WE.Potential[mV]'].values
#     ax.plot(x,y, label = 'Voltammetry')
#     break;
# ax.legend()
# fig.show()
