from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.plot_cv_data import plot_multiple_curves_region
from data_analysis.plot_cv_data import plot_curve
from plotting_library_carina import standard_figure_settings_carina

standard_figure_settings_carina(8.5, 5.5)
directory = 'W:\\alex_yves\Experiments\Carina Fuss\CF002\Autolab data\Strip4\\'

# plot prescan
# fname = 'measurement(1).txt'
# plot_curve(directory, fname)

# plot the three cyclic voltammetry scans
fname = 'measurement(3).txt'
# pot_region = [0.8, 1]
# plot_curve(directory, fname, pot_region)
plot_curve(directory, fname)


