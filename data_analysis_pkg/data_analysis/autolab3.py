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
                        'measurment_fname', 'measurement_up_time', 'measurement_up_current', 'measurement_up_potential', # actual measurment
                        'measurement_down_time', 'measurement_down_current', 'measurement_down_potential', # actual measurment
]

        self.dataFrame = pd.DataFrame(columns = self.columns)
        self.indices = {}

    # Import all methods from other files.

    from ._autolab3_add import (add_data_dissolution, add_data_plating,
                                 add_data_measurement, add_data,add_data_measurement_device)
    from ._autolab3_plots import (plot_all_measurements, plot_multiple_measurements,
                                  plot_multiple_measurements_normalized)
    from ._autolab3_process import (smoothen_data, adjust_for_local_min,find_peak_general, normalize, data_processing, cathodic_signal, save_raw_data)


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
