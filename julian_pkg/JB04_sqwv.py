#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr 14 11:10:20 2021

@author: juli
"""
import os, sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit
import pandas as pd
import matplotlib as mpl

from auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement


path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/JB04 (SqWV inVitro 25uM)"
save_folder_dir = '/Users/juli/Desktop/BachelorarbeitLBB/localData/JB05/2_5uM_2/'

#Set the concentration folder
folder_prefix  = 'OD'
od_concentrations = ['01']


standard_figure_settings()
mpl.rcParams['legend.frameon'] = True




am = Autolab_Measurement()




am.add_mulitple_measurements(path_to_measurements)




am.plot_all_measurements(pot_region=(-0.2,0.4))

# am.plot_multiple_measurements(pot_region=(-0.3, 0.5), color_list=('r', 'b','b','r', 'b', 'r', 'r', 'b'))
am.plot_multiple_measurements(pot_region=(-0.3, 0.5), save_name='all_measurements_overlap')


am.plot_multiple_measurements(pot_region=(-0.9, 0.8), save_name='all_measurements_overlap_full_range')
charge = am.get_charge_F12()

charge.plot.scatter(x = 'label', y = 'charge_peak_F12')





# # file_directory  = path_to_measurements + '/Test2/'
# # file_name = 'measurement(three)_raw.txt'
# data = pd.read_csv(file_directory + file_name, delimiter = ';')
    
# data.plot(x = 'WE(1).Forward.Potential (V)', y = ['WE(1).Forward.Current (A)','WE(1).Backward.Current (A)'])

    
    