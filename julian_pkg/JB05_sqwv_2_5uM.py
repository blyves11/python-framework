#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 16 10:11:27 2021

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

path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB04 (SqWV)/"
save_folder_dir = '/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05/2_5uM_2/'


# am = Autolab_Measurement()


# path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05 (SqWV inVitro 2_5uM)/Run1/"


# am.add_mulitple_measurements(path_to_measurements, label_postfix='Run1')

# path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05 (SqWV inVitro 2_5uM)/Run2/"

# am.add_mulitple_measurements(path_to_measurements, label_postfix='Run2')


# am.plot_all_measurements(pot_region=(-0.2,0.4))

# # am.plot_multiple_measurements(pot_region=(-0.3, 0.5), color_list=('r', 'b','b','r', 'b', 'r', 'r', 'b'))
# am.plot_multiple_measurements(pot_region=(-0.3, 0.5), save_name='all_measurements_overlap')
# charge = am.get_charge_F12_fix_peak(smoothen_data=(False))


# charge.plot.scatter(x = 'label', y = 'charge_peak_F12_fixP')

# am.plot_fits()



path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05 (SqWV inVitro 2_5uM)/plots/"

am = Autolab_Measurement()


path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05 (SqWV inVitro 2_5uM)/plots/Run1/"
am.add_mulitple_measurements(path_to_measurements, label_prefix='Run1_')

path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05 (SqWV inVitro 2_5uM)/plots/Run2/"
am.add_mulitple_measurements(path_to_measurements, label_prefix='Run2_')

am.plot_all_measurements(pot_region=(-0.2,0.4))
am.plot_multiple_measurements(pot_region=(-0.3, 0.5))

am.plot_multiple_measurements(pot_region=(-1, 0.8), save_name = 'compare_runs_full_range')

charge = am.get_charge_F12_fix_peak(smoothen_data=(False))

fig, ax = plt.subplots(1)

charge.plot.scatter(x = 'label', y = 'charge_peak_F12_fixP',ax = ax)
fig.savefig(path_to_measurements + 'charge_vs_label.png', dpi=600, format='png')
plt.show()

am.plot_fits()
