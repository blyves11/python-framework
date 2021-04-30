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


from auxilliaries.plotting_library import standard_figure_settings
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement

standard_figure_settings()

path_to_measurements = "/Volumes/alex_yves/Experiments_confidential/Julian Brönnimann/JB08/"

measurement_files = sorted(os.listdir(path_to_measurements))


tests = []
for file_name in measurement_files:
    if 'txt' in file_name or 'TXT' in file_name:
        test = pd.read_csv(path_to_measurements + file_name, delimiter = '\t')
        if len(test) > 1000:
            tests.append([test, file_name])
    
    
fig, ax = plt.subplots(1)
ax2 = ax.twinx()
ax.set_ylabel('WE.Current[mA]')
ax2.set_ylabel('WE.Potential[mV]')

for test in tests:
    data = test[0]
    data['WE.Current[nA]'] = data['WE.Current[nA]'].rolling(window = 20).mean()
    filename = test[1]
    if '10k' in filename:
        data['WE.Current[nA]'] = data['WE.Current[nA]']/10000
    else:
        data['WE.Current[nA]'] = data['WE.Current[nA]']/15000
    data.plot(x = 'Time[ms]', y = 'WE.Current[nA]', ax = ax, label = filename)
    # data.plot(x = 'Time[ms]', y = 'WE.Potential[mV]', ax = ax2, linewidth = 0.1, label = filename, legend = False)
    
    
fig.show()