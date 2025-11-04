## Example of a plotting/ data analysis script

# <editor-fold desc="specify data">
# edit entry details
import pandas as pd

entries = [
    # ---- [directory (optional), folder, concentration, condition] ----
    # with the first entry measurements from different experiments (folders) can be combined and plotted together
    [0, 6, 5, '5µg/ml_1MKI_1MKCl'],
    [0, 8, 2, '2µg/ml_1MKI_1MKCl'],
    [0, 10, 2, '2µg/ml_1MKI_1MKCl'],
    [0, 12, 5, '5µg/ml_1MKI_1MKCl'],
    [0, 14, 0.2, '0.2µg/ml_1MKI_1MKCl'],
    [1, 10, 10, '10µg/ml_1MKCl_1MKI_blood'],
    [1, 12, 30, '30µg/ml_1MKCl_1MKI_blood'],
    [1, 13, 2, '2µg/ml_1MKCl_1MKI_blood'],
    [1, 261, 30, '30µg/ml_2108_1MKCl_1MKI_blood'],
]

# </editor-fold>

# <editor-fold desc="analysis options">

#if True the folder is added putting each measument in a unique group
folder_in_label = False


# True if measured on device instead of Autolab
tested_on_device = True
# specify concentration unit
analyte_concentration_unit = 'µg/mL'

#colorscheme:
# 'individual' for easily distiguishable
# 'hemetron' for hemetron colors
# 'gradient' for gradient
colorscheme = 'individual'

# enable for debugging
debugging_mode = False


# dose response
dose_analysis = True # enable dose response
set_LOD_fit_args = [0,0] # set boundaries for which data points [start, end] to use for fitting

# bar plot
bar_plot = True # enable bar plot

# </editor-fold>

# <editor-fold desc="import libraries">
from auxilliaries.plotting_library import figure_settings_documentation, standard_figure_settings_no_lines
from data_analysis.autolab3 import Autolab_Measurement, make_lists
import numpy as np
import matplotlib as mpl
import matplotlib.pylab as plt
import pandas
import os
import sys
from scipy.stats import levene, ttest_ind
from tkinter.simpledialog import askstring
import microfluidics_tools.plotting_library_microfluidics as pl


# </editor-fold>


baseDir0 = os.path.dirname(__file__)
# <editor-fold desc="setup">
base_dirs = {0: os.path.abspath(os.path.join(baseDir0,'..','Library/CloudStorage/OneDrive-HemetronAG/Dateien von Alex Tanno - HemetronData/Experiments_confidential/_triple_channel_fluidics/250826_LH_saturation_electrochem')),
             1: os.path.abspath(os.path.join(baseDir0,'..','Library/CloudStorage/OneDrive-HemetronAG/Dateien von Alex Tanno - HemetronData/Experiments_confidential/_triple_channel_fluidics/250820_LH_saturation_in_YB_blood'))}
description = os.path.split(baseDir0)[-1]

try:
    os.makedirs(os.path.join(baseDir0, "Results"))
except FileExistsError:
    pass

if debugging_mode:
    plot_name = 'debugging'
else:
    #plot_name = askstring('plot name', 'Name your plot:') # popup window input
    plot_name = input('Name your plot:\n')
try:
    os.makedirs(os.path.join(os.path.join(baseDir0, "Results"),plot_name))
except FileExistsError:
    pass

saveDir = os.path.join(os.path.join(baseDir0, "Results"),plot_name)


# </editor-fold>

# <editor-fold desc="make list from entries">
legend_label_list, concentration_list, concentration_list_log, condition_list, folder_list  = make_lists(entries, folder_in_label,analyte_concentration_unit)
# </editor-fold>()
# <editor-fold desc="read raw data into data frame">
am = Autolab_Measurement()



if tested_on_device:
    for baseDirIndex,folder,concentration,condition,leg_label in zip([e[0] for e in entries],folder_list, concentration_list, condition_list, legend_label_list):
        baseDir = base_dirs.get(baseDirIndex)
        directory = os.path.join(baseDir, str(folder) + '/')
        fname = 'CSV.txt'
        am.add_data_measurement_device(directory, fname, str(folder),  concentration=concentration, condition=condition, legend_label=leg_label)
        try:
            am.add_data_scanDown_device(directory, fname, str(folder),  concentration=concentration, condition=condition, legend_label=leg_label)
        except:
            pass
else:
    for folder,concentration,condition,leg_label in zip(folder_list, concentration_list, condition_list, legend_label_list):
        directory = os.path.join(baseDir0, str(folder)+'/')
        plate = 'measurement(2).txt'
        fname = 'measurement(3).txt'
        scanDown = 'measurement(6).txt'
        am.add_data_plating(directory, plate, str(folder))
        am.add_data_measurement(directory, fname, str(folder),  concentration=concentration, condition=condition, legend_label=leg_label)
        am.add_data_scanDown(directory, scanDown, str(folder))


# </editor-fold>

# <editor-fold desc="data processing">
# rerouting terminal output to textfile
old_stdout = sys.stdout
log_file = open(saveDir + '_data_summary.txt', 'w')
sys.stdout = log_file

try:
    scanDown_peak_list=[]
    scanUp_peak_list=[]
    pot_range=[]
    Down_Up_range=[]
    range_peak_min =[]
    threshold_min_pot =[]
    threshold_min_pot_peak = []

    for i in range(am.dataFrame.shape[0]):
       temp_df = pd.DataFrame()
       scanDown_potential = am.dataFrame['scanDown_potential'].values[i]
       scanUp_potential = am.dataFrame['measurement_up_potential'].values[i]
       scanDown_current = am.dataFrame['scanDown_current'].values[i]
       scanUp_current = am.dataFrame['measurement_up_current'].values[i]
       scanDown_peak_list.append(scanDown_potential[np.argmin(scanDown_current)])
       pot_range.append(scanDown_potential[-1] - scanDown_potential[np.argmin(scanDown_current)])

       for index, value in enumerate(scanDown_current):
           if value < -1e-5:
               threshold = index
               break



       temp_df['measurement_up_potential'] = scanUp_potential
       temp_df['measurement_up_current'] = scanUp_current
       temp_df = temp_df[temp_df['measurement_up_potential'] <= 0.25]
       scanUp_peak_list.append(temp_df['measurement_up_potential'].to_numpy()[np.argmax(temp_df['measurement_up_current'].to_numpy())])
       Down_Up_range.append(temp_df['measurement_up_potential'].to_numpy()[np.argmax(temp_df['measurement_up_current'].to_numpy())] - scanDown_potential[np.argmin(scanDown_current)])
       range_peak_min.append(-scanDown_potential[-1] + temp_df['measurement_up_potential'].to_numpy()[np.argmax(temp_df['measurement_up_current'].to_numpy())])


    am.dataFrame['pot_rangeI2']= pot_range
    am.dataFrame['condition'] = condition_list
    am.dataFrame['scanDown_peak_pot'] = scanDown_peak_list
    am.dataFrame['pot_range_Au_I2'] = Down_Up_range
    am.dataFrame['min_pot_Au_peak'] = range_peak_min

except:
    pass



if not debugging_mode:

    print(description)
    if tested_on_device:
        am.data_processing(window_size=15, cutoff=0.8, r=0.1, lower_pot=-0.4, interval_time=0.01, LOD_fit_args=set_LOD_fit_args)
    else:
        am.data_processing(window_size=15, cutoff=0.3, r=0.1, lower_pot=-0.4, interval_time=0.0244, LOD_fit_args=set_LOD_fit_args)

    # resetting system output to terminal
    sys.stdout = old_stdout
    log_file.close()
    # </editor-fold>

    # <editor-fold desc="plotting">
    # plotting
    figure_settings_documentation(figsize_x = 13, figsize_y = 8, colorscheme = colorscheme)

    # data_processing must be performed prior to plotting
    # # ### standard plotting
    am.plot_measurements(save_name= plot_name + '_raw_data',
                                  x_name = 'measurement_up_potential', y_name = 'measurement_up_current',
                         colorscheme = colorscheme, save_dir = saveDir)

    am.plot_measurements(save_name= plot_name + 'plating',
                                  x_name = 'plating_time', y_name = 'plating_current',
                         colorscheme = colorscheme, save_dir = saveDir)

    am.plot_measurements(save_name= plot_name + '_smooth_data',
                                  x_name = 'measurement_up_potential', y_name = 'smooth_measurement_up_current',
                         colorscheme = colorscheme, save_dir = saveDir)
    try:

        am.plot_measurements(save_name=plot_name + '_scanDown',
                           x_name='scanDown_potential', y_name='scanDown_current',
                           colorscheme=colorscheme, save_dir=saveDir)

    except:
        pass
    # </editor-fold>

    # <editor-fold desc="csv file">
    # Saving part of the dataframe into a csv file
    # edit columns to add or remove specific data
    # header list can be used to make new column titles more readable
    columns = ['label', 'condition','concentration', 'legend_label', 'smooth_measurement_up_current_current_max', 'smooth_measurement_up_current_current_max_mean', 'smooth_measurement_up_current_current_max_std', 'smooth_measurement_up_current_current_max_cv']
    header = ['folder num', 'condition','concentration [pM]', 'legend label', 'anodic_peak', 'anodic_mean', 'anodic_std', 'anodic_cv']
    am.save_raw_data(csv_name= plot_name + '_data.csv', columns=columns, header=header,save_dir = saveDir)
    am.save_df(save_dir = saveDir , df_name=  plot_name+'_full_dataframe')

    ## Plots for plating potential
    # try:
    #     for cond in list(set(condition_list)):
    #        pl.figure_settings_documentation()
    #        df = am.dataFrame[am.dataFrame['condition'] == cond]
    #         #plt.plot(df['pot_range_Au_I2'], df['smooth_measurement_up_current_current_max'], label = cond, linestyle='None')
    #         #plt.plot(df['min_pot_Au_peak'], df['smooth_measurement_up_current_current_max'], label = cond, linestyle='None')
    #
    #         #plt.plot(df['scanDown_peak_pot'], df['smooth_measurement_up_current_current_max'], label=cond, linestyle='None')
    #
    #     plt.legend()
    #     plt.ylabel('current_max')
    #     plt.xlabel('minPot_peak - threshold')
    #     plt.tight_layout()
    #
    #     plt.savefig(f'{saveDir}\\plating_shift_threshold_vs_current_peak.png')
    #     plt.close()
    #
    #     for cond in list(set(condition_list)):
    #        pl.figure_settings_documentation()
    #        df = am.dataFrame[am.dataFrame['condition'] == cond]
    #
    #        plt.plot(df['pot_rangeI2'], df['smooth_measurement_up_current_current_max'], label=cond, linestyle='None')
    #
    #     plt.legend()
    #     plt.ylabel('current_max')
    #     plt.xlabel('minPot - I2_current_peak_pot')
    #     plt.tight_layout()
    #
    #     plt.savefig(f'{saveDir}\\plating_shift_vs_current_peak.png')
    #     plt.close()
    # except:
    #     pass
    # </editor-fold>

    # <editor-fold desc="dose response">
    if dose_analysis:
        old_stdout = sys.stdout
        log_file = open(am.dataFrame['directory'].values[0] + plot_name + '_dose_summary.txt', 'w')
        sys.stdout = log_file

        print(description)
        am.plot_dose(y_name = 'smooth_measurement_up_current_current_max', y_axis_label='current [A]', save_name=plot_name + '_anodic_dose', analyte_concentration_unit=analyte_concentration_unit,save_dir = saveDir)
        #am.plot_dose(y_name = 'integrated_norm_signal', y_axis_label='signal [AU]', save_name=plot_name + '_cathodic_integral_dose', analyte_concentration_unit=analyte_concentration_unit, save_dir = saveDir)
        #am.plot_dose(y_name = 'cathodic_potential_signal', y_axis_label='signal [AU]', save_name=plot_name + '_cathodic_potential_dose', analyte_concentration_unit=analyte_concentration_unit, save_dir = saveDir)


        sys.stdout = old_stdout
        log_file.close()
    # </editor-fold>

    # <editor-fold desc="bar plot">
    if bar_plot:

        figure_settings_documentation(figsize_x = 13, figsize_y = 15, colorscheme = colorscheme)
        am.plot_bars(y='smooth_measurement_up_current_current_max',y_label='current [A]', save_name=plot_name + '_anodic', save_dir = saveDir)
        #am.plot_bars_CV2(y='smooth_measurement_up_current_current_max_cv', y_label='Coefficient of variation (CV)',save_name=plot_name + '_CV_barplot_Ftest',save_dir=saveDir)
        #am.plot_bars(y='cathodic_potential_signal_background_subtracted', y_label='signal [AU]', save_name=plot_name + '_cathodic', save_dir = saveDir)
        #am.plot_bars(y='weighted_signal' , y_label='normalized signal [AU]', save_name=plot_name + '_weighted', save_dir = saveDir)

    # </editor-fold>





