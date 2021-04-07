""" Testing the new structure of the autolab2 class"""

from auxilliaries.plotting_library import standard_figure_settings
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
import matplotlib as mpl

standard_figure_settings()
mpl.rcParams['legend.frameon'] = True


path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/testMeasurements/CF013/Autolab Data"
save_folder_dir = "/Users/juli/Desktop/BachelorarbeitLBB/localData/testMeasurements/CF013"

#Set the concentration folder
# concentration_folder_name  = 'OD00'
# od_concentrations = ['05']


am = Autolab_Measurement()

am.add_mulitple_measurements(path_to_measurements)

# am.find_peak()

# am.exploration_fit(objective = 'f12', fix_peak=(True), initial_guess=(True), limit_range=(True))

# am.exploration_fit(objective = 'f12', fix_peak=(False), initial_guess=(True), enable_bounds=(True), limit_range= True)  

# am.exploration_fit(objective = 'f123', fix_peak=(False), initial_guess=(True), limit_range=(False))

a = am.get_charge_F12_fix_peak()
a = am.get_charge_F12()

am.evaluate_r_squared()

am.plot_fits(save_dir=save_folder_dir)

# am.save_df(save_folder_dir, 'test')
