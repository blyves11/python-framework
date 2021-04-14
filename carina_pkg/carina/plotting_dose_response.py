from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.plot_cv_data import plot_multiple_curves_region
from data_analysis.plot_cv_data import plot_curve
from plotting_library_carina_new import standard_figure_settings_carina
import numpy as np
import matplotlib.pyplot as plt

from data_analysis import autolab


def plot_cv():
    am = autolab.Autolab_Measurement()

    directory = ['W:\\alex_yves\Experiments_confidential\Carina Fuss\master_project\CF001\Autolab Data\Strip5\\']

    fname = ['measurement(3).txt']

    # labels = ['22', '23', '24', '25', '26']

    standard_figure_settings_carina()

    for i in range(len(directory)):
        # am.add_data(directory[i], fname[i], label=labels[i])
        am.add_data(directory[i], fname[i])

    # am.plot_all(pot_region=[0,0.5])
    # am.plot_multiple_curves(pot_region=[0,0.5], save_name = 'test')
    am.plot_multiple_curves(pot_region=[-0.5, 2], save_name='test5')
    # am.find_charge()

    # print(am.dataFrame)


if __name__ == '__main__':
    plot_cv()