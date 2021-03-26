""" Testing the new structure of the autolab2 class"""

from auxilliaries.plotting_library import standard_figure_settings
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
import matplotlib as mpl

standard_figure_settings()
mpl.rcParams['legend.frameon'] = True


path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/testMeasurements/"
save_folder_dir = '/Users/juli/Desktop/BachelorarbeitLBB/localData/Plots/'

#Set the concentration folder
concentration_folder_name  = 'OD00'
od_concentrations = ['05']


am = Autolab_Measurement()

am.add_mulitple_measurements(path_to_measurements+concentration_folder_name)

# am.find_peak()

# am.fit_F12()

# am.find_charge_gauss()

# am.exploration_fit(objective = 'f123', fix_peak=(True), initial_guess=(True))

# am.plot_fits(save_dir=save_folder_dir)

# am.evaluate_r_squared()

a = am.get_charge_F12()

am.save_df(save_folder_dir, 'test')
