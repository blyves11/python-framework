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
The autolab2 class is split up into different subfiles, each containing multiple functions:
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
                        'target_fname', 'target_quantity', 'target_unit',
                        'prescan_fname', 'prescan_up_time', 'prescan_up_current', 'prescan_up_potential', #prescan
                        'prescan_down_time', 'prescan_down_current', 'prescan_down_potential', 'prescan_current', 'prescan_potential', #prescan
                        'dissolution_fname', 'dissolution_time', 'dissolution_current', 'dissolution_potential', #disolution
                        'plating_fname','plating_time', 'plating_current', 'plating_potential', #plating
                        'measurment_fname', 'measurement_up_time', 'measurement_up_current', 'measurement_up_potential', # actual measurment
                        'measurement_down_time', 'measurement_down_current', 'measurement_down_potential', # actual measurment
                        'postscan_fname',  'postscan_up_time', 'postscan_up_current', 'postscan_up_potential', # postscan measurment
                        'postscan_down_time', 'postscan_down_current', 'postscan_down_potential', # postscan measurement
                        'reference_measurment_fname', 'reference_measurement_up_time', 'reference_measurement_up_current', 'reference_measurement_up_potential', # actual measurement
                        'reference_measurement_down_time', 'reference_measurement_down_current', 'reference_measurement_down_potential', # actual measurement
                        'reference_postscan_fname',  'reference_postscan_up_time', 'reference_postscan_up_current', 'reference_postscan_up_potential', # reference_postscan measurment
                        'reference_postscan_down_time', 'reference_postscan_down_current', 'reference_postscan_down_potential', # reference_postscan measurement
                        'impedance_fname', 'impdance_frequency', 'impedance_Z_real', 'impedance_Z_negimag', 'impedance_magnitude', 'impedance_negphase', 'impedance_acceptable', #impedance measurement
                        'OCP_fname_first', 'OCP_time_first', 'OCP_potential_first', 'OCP_value_first', # first OCP measurement
                        'OCP_fname_second', 'OCP_time_second', 'OCP_potential_second', 'OCP_value_second',
                        'measurement_up_current2','measurement_up_current3','measurement_up_current4','measurement_up_current5',
                        'measurement_up_potential2','measurement_up_potential3','measurement_up_potential4','measurement_up_potential5',
                        'reference_up_potential2','reference_up_potential3','reference_up_potential4','reference_up_potential5',
                        'reference_up_current2','reference_up_current3','reference_up_current4','reference_up_current5','full_current','full_time','full_potential','max_prescan','cutoff_current'] # second OCP measurement


        self.dataFrame = pd.DataFrame(columns = self.columns)

    # Import all methods from other files.

    from ._autolab2_add import (add_data_dissolution, add_data_plating, add_target, add_gold_concentration, add_data_reference_measurement,
                                add_data_impedance, add_data_measurement, add_data_prescan, add_mulitple_measurements,
                                add_mulitple_measurements_multi_concentrations, add_data_measurement_switches,
                                add_data_measurement_sqv, add_data_prescan_galv, add_data_OCP, add_data_plating_galv,add_cycles,
                                add_plating_potential, add_data_prescan_switches,add_data_measurement_TIM,add_data_measurement_full_current,add_data_measurement_device)
    from ._autolab2_plots import (plot_all_measurements, plot_all_measurements_impedance, plot_multiple_measurements,plot_multiple_measurements_normalized_to_plating,
                                  plot_multiple_measurements_normalized, plot_multiple_measurements_impedance, plot_measurement_comparison, plot_fits,
                                  plot_multiple_measurements_twoinone, plot_multiple_measurements_normalized_to_pos)

    from ._autolab2_process import (substract_prescans, find_max, smoothen_data, find_peak, find_charge_gauss, find_tot_max, evaluate_r_squared, fit_F12, adjust_for_local_min,
                                    get_charge_F12, get_charge_F12_fix_peak, readoutv2_integrate, get_OCP_values, get_plating_potentials,adjust_for_local_min,find_derivative,linear_substraction,find_peak_substracted,linear_gauss_substraction,
                                    integrated_signal,integrated_signal_absolute, integrated_normalized_signal, readout_integrate_zeroing, readout_integrate_normalized,find_peak_general_paper_substraction,exponential_substraction,
                                    find_peak_shift,substract_reference,find_peak_general, normalize, normalize_by_reference_peak, data_processing, cathodic_signal, save_raw_data,find_peak_derivative)

    from ._autolab2_explorations import (exploration_prescan_measurement_overlap, exploration_find_peak, exploration_fit, exploration_readoutv2_integrate, exploration_readoutv2_linear_reg)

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
