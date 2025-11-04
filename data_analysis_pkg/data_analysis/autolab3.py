# -*- coding: utf-8 -*-

import sys
import numpy as np
import matplotlib.pyplot as plt
import csv
import pandas as pd
from pathlib import Path
from scipy.optimize import curve_fit
from scipy.signal import butter,filtfilt
import auxilliaries_pkg.auxilliaries.constants as con
from auxilliaries_pkg.auxilliaries.plotting_library import standard_figure_settings
# from sven import sven_figure_settings
from .objectives import *


"""
This is the main file for the autolab2 class.
The autolab3 class is split up into different subfiles, each containing multiple functions:
 * _autolab_add.py
 * _autolab_plots.py
 * _autolab_processing.py
 * _autolab_exploration.py

To Do:
implement statistical evaluation

plot individual impedance: not urgent
add_data_plating: not urgent
add_data_dissolution: implement not urgent


"""




class Autolab_Measurement(): #Autolab Main Class
    """This class contains one or multiple autolab experiments
    It can be used to extract the data form the txt files
    Plot the data
    and analize the data
    """

    def __init__(self):
        "sets up and empty pandas dataframe where the data can be loaded"

        self.columns = ['directory', 'label', 'concentration','condition','legend_label',
                        'dissolution_fname', 'dissolution_time', 'dissolution_current', 'dissolution_potential', #disolution
                        'plating_fname','plating_time', 'plating_current', 'plating_potential', #plating
                        'scanDown_fname','scanDown_time', 'scanDown_current', 'scanDown_potential', #scanDown
                        'measurment_fname', 'measurement_up_time', 'measurement_up_current', 'measurement_up_potential', # actual measurment
                        'measurement_down_time', 'measurement_down_current', 'measurement_down_potential', # actual measurment
                        'OCP_time', 'OCP_potential'
]

        self.dataFrame = pd.DataFrame(columns = self.columns)
        self.indices = {}

    # Import all methods from other files.

    from ._autolab3_add import (add_data_dissolution, add_data_plating, add_data_scanDown, add_data_scanDown_device,add_data_measurement_device_hashtag,
                                 add_data_measurement, add_data,add_data_measurement_device,add_direct, add_cycles, add_OCP)
    from ._autolab3_plots import (plot_dose,plot_bars, plot_measurements,plot_all_measurements, plot_multiple_measurements)
    from ._autolab3_process import (smoothen_data, adjust_for_local_min,find_peak_general, normalize, data_processing,
                                    cathodic_potential_signal, cathodic_integral, save_raw_data, determine_mean_std, fit_line,
                                    compute_weighted_signal, determine_LOD, lin_fit, smoothen_data_butter,pot_shift,adjust_for_local_min2, substract_background)


    def save_df(self, save_dir, df_name):
        """
        Save the whole dataframe in given directory.
        """
        # Create the directory if needed
        save_dir += '/' if save_dir[-1] != '/' else ''
        Path(save_dir).mkdir(parents=True, exist_ok=True)
        self.dataFrame.to_csv(save_dir + df_name + '.csv')

#%%

#%%


def make_lists(entries, folder_in_label, analyte_concentration_unit ):
    folder_list = []
    concentration_list = []
    condition_list = []
    concentration_list_log = []
    legend_label_list = []
    for entry in entries:   #entry can contain 3 or 4 elements (without & with other paths)
        folder_list.append(entry[len(entry)-3])
        concentration_list.append(entry[len(entry)-2])
        condition_list.append(entry[len(entry)-1])
        if entry[len(entry)-1] == 0:
            concentration_list_log.append(0.001)
        else:
            concentration_list_log.append(entry[len(entry)-2])
        if folder_in_label==True:
            legend_label_list.append(str(entry[len(entry)-2]) + ' ' + analyte_concentration_unit + ' - ' + entry[len(entry)-1] + ' folder ' + str(entry[len(entry)-3]))
        else:
            legend_label_list.append(str(entry[len(entry)-2]) + ' ' + analyte_concentration_unit + ' - ' + entry[len(entry)-1])

    return legend_label_list, concentration_list, concentration_list_log, condition_list, folder_list,