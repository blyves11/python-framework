#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 16 10:32:37 2021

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

path_to_measurements = "/Volumes/jbroennim/alex_yves/Experiments_confidential/Julian Brönnimann/JB07/data/"



am = Autolab_Measurement()

am.add_mulitple_measurements(path_to_measurements)

cycle = plt.rcParams['axes.prop_cycle'].by_key()['color']

cmap = (cycle[5],cycle[6],cycle[2],cycle[7],cycle[8],cycle[1],cycle[1],cycle[1],cycle[1],cycle[0],cycle[0],cycle[4],cycle[4],cycle[3])

# am.plot_multiple_measurements_impedance(save_name='all_impedance')
# am.plot_multiple_measurements(pot_region=(-0.8, 0.2), color_list=cmap,save_name='all_VI_cut')

am.plot_multiple_measurements(x='plating_time', y = 'plating_current', pot_region=(30, 100),x_axis_label= 'time in [s]',save_name='all_plating_')


fig, ax = plt.subplots(1)
ax.set_xlabel('Time in [s]')
ax.set_ylabel('Current in [A]')
ax2 = ax.twinx()
ax2.set_ylabel('Potential in [V]')
for _,row in am.dataFrame.iterrows():
    try:
        time_total = np.concatenate((row.plating_time, row.measurement_up_time + row.plating_time.max()))
        current_total = np.concatenate((row.plating_current, row.measurement_up_current))
        # current_total = current_total/row.measurement_up_current[0]*-2e-5
        potential_total = np.concatenate((row.plating_potential, row.measurement_up_potential))
        p = ax.plot(time_total, current_total, label = row.label, linewidth = 0.8)
        ax.axvline(x = row.plating_time.max(), color = 'gray', linewidth = 0.2, linestyle = '--')
        ax2.plot(time_total, potential_total, linewidth = 0.2, linestyle = '--')
    except: 
        pass
ax.legend()
ax.axhline(y =0, color = 'black', linewidth = 0.2, linestyle = '-')
save_name = 'plating_stripping'
fig.savefig(am.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
                
fig, ax = plt.subplots(1)
ax.set_ylabel('Current in [A]')
ax.set_ylabel('Potential in [V]')
for _,row in am.dataFrame.iterrows():
    try:
        time_total = np.concatenate((row.plating_time, row.measurement_up_time + row.plating_time.max()))
        current_total = row.measurement_up_current
        # current_total = current_total/row.measurement_up_current[0]*-2e-5
        potential_total = row.measurement_up_potential
        p = ax.plot(potential_total, current_total, label = row.label, linewidth = 0.8)
    except: 
        pass
ax.legend()
ax.axhline(y =0, color = 'black', linewidth = 0.2, linestyle = '-')
save_name = 'plating_stripping_ui'
fig.savefig(am.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
                


# # Compare all YB071

# path_to_measurements = "/Volumes/alex_yves/Experiments_confidential/Julian Brönnimann/YB071_MS016_comparison/"



# am = Autolab_Measurement()

# am.add_mulitple_measurements(path_to_measurements)

# cycle = plt.rcParams['axes.prop_cycle'].by_key()['color']

# cmap = (cycle[5],cycle[6],cycle[2],cycle[7],cycle[8],cycle[1],cycle[1],cycle[1],cycle[1],cycle[0],cycle[0],cycle[4],cycle[4],cycle[3])

# #am.plot_multiple_measurements_impedance(save_name='all_impedance')
# #am.plot_multiple_measurements(pot_region=(-0.1, 0.2),save_name='all_VI_cut')
               
# fig, ax = plt.subplots(1)
# ax.set_ylabel('Current in [A]')
# ax.set_ylabel('Potential in [V]')
# for _,row in am.dataFrame.iterrows():
#     try:
#         # time_total = np.concatenate((row.plating_time, row.measurement_up_time + row.plating_time.max()))
#         current_total = row.measurement_up_current
#         current_total = current_total/row.measurement_up_current[0]*-2e-5
#         potential_total = row.measurement_up_potential
#         p = ax.plot(potential_total, current_total, label = row.label, linewidth = 0.8)
#     except: 
#         pass
# ax.legend()
# ax.axhline(y =0, color = 'black', linewidth = 0.2, linestyle = '-')
# save_name = 'plating_stripping_ui'
# fig.savefig(am.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
                

