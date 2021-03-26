#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 01
Option 1: Apply zero concentration hypothesis and check fit error
Created on Wed Mar  3 11:22:17 2021

@ thor: juli
"""
import os, sys
from pathlib import Path

from auxilliaries.plotting_library import standard_figure_settings
import numpy as np
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement

from IPython import get_ipython
get_ipython().run_line_magic('matplotlib', 'inline')

path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/testMeasurements/"
save_folder_dir = '/Users/juli/Desktop/BachelorarbeitLBB/localData/JB01 (Peak Detection with ZeroCharge Hypothesis)/'
folder_prefix  = 'OD'


standard_figure_settings()

if __name__ == '__main__':
    
    od_concentration = '10'
    concentration_folder = folder_prefix + od_concentration + '/'
    am = Autolab_Measurement()
    
    #Go through the test folders and add measurement data

    _dir= path_to_measurements + concentration_folder
    sys.stdout.write('Add Data to DataFrame..')
    for test_folder in sorted(os.listdir(_dir)):
        if os.path.isdir(_dir + test_folder) and ('Test' in test_folder or 'Strip' in test_folder):
            
            test_label = test_folder + '_OD_' + od_concentration
    
            am.add_data_prescan(_dir + test_folder + '/', next(filter(lambda txt: '(1).txt' in txt, sorted(os.listdir(_dir + test_folder)))), test_label)
            am.add_data_measurement(_dir + test_folder + '/', next(filter(lambda txt: '(3).txt' in txt, sorted(os.listdir(_dir + test_folder)))), test_label)
    sys.stdout.write('\n')
    
    #create new dict for concentration if needed:
    save_dir = save_folder_dir + folder_prefix + od_concentration
    Path(save_dir).mkdir(parents=True, exist_ok=True)
    
    ###Processing###
    
    #Apply old Gauss Fit algo
    save_dir_gauss = save_folder_dir + folder_prefix + od_concentration + '/' + 'gauss_fit'
    Path(save_dir_gauss).mkdir(parents=True, exist_ok=True)
    am.find_charge_gauss(save_dir = save_dir_gauss + '/')
    
        
    # #Apply zero charge hypothesis
    # save_dir_zerocharge = save_folder_dir + folder_prefix + od_concentration + '/' + 'zero_charge_hypothesis'
    # Path(save_dir_zerocharge).mkdir(parents=True, exist_ok=True)
    # am.apply_zero_charge_hypothesis(save_dir = save_dir_zerocharge + '/')
    
    
    # #create new dict for prescan measurement overlap 
    # save_dir_13_overlap = save_folder_dir + folder_prefix + od_concentration + '/' + '13_overlap'
    # Path(save_dir_13_overlap).mkdir(parents=True, exist_ok=True)
    # am.plot_prescan_measurement_overlap(save_dir = save_dir_13_overlap + '/')

 
    # #create new dict for zero charge hypothesis on prescan
    # save_dir_ZCH_prescan = save_folder_dir + folder_prefix + od_concentration + '/' + 'ZCH_prescan'
    # Path(save_dir_ZCH_prescan).mkdir(parents=True, exist_ok=True)
    # am.apply_zero_charge_hypothesis_prescan(save_dir = save_dir_ZCH_prescan + '/')

    #am.plot_prescan_measurement_overlap(label = test_label, save_direction = path_to_measurements + concentration_folder + '/' + test_label + '/', show_figure=True)
    #am.aplly_zero_charge_hypo()
    
    
    
    am.find_max_new()