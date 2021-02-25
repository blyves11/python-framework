from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
from auxilliaries.SL_plotting_library import SL_figure_settings
import numpy as np


if __name__ == '__main__':
    am = Autolab_Measurement()

    exp = 'SL51'
    appendix = ''
    directory = 'Z:/Experiments_confidential/Stephan_Leuch/' + exp + appendix + '/'
    # names = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11']

    names = range(2, 3)

    dir_list = []
    fname = exp + "_Test_"
    label = names

    SL_figure_settings()

    for name in names:

        if name < 10:
            name = '0' + str(name)

        dir = directory + exp + '_Test_' + str(name) + '/'
        am.add_data_measurement(dir, fname + str(name) + '(3).txt', str(name))
        am.add_data_prescan(dir, fname + str(name) + '(1).txt', str(name))
        am.add_data_impedance(dir, fname + str(name) +'(4).txt', str(name))

    #am.plot_all_measurements(save_name= 'test0', x = 'prescan_up_potential', y='prescan_up_current')
    am.substract_prescans()
    #am.plot_all_measurements(save_name= 'test', x = 'substracted_prescan_potential', y='substracted_prescan_current')
    am.plot_all_measurements_impedance(save_name= 'Impedance plot', x = 'impdance_frequency', y='impedance_magnitude')
    # am.plot_all_measurements(save_name= 'test')
    am.plot_multiple_measurements(x = 'measurement_up_potential', y ='measurement_up_current',
                                   x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                                   pot_region = '', save_name = 'Multiple Curves Plot', index_list = '')
    am.plot_multiple_measurements_impedance(x='impdance_frequency', y='impedance_magnitude',
                                  x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
                                  pot_region='', save_name='Multiple Impedances Plot', index_list='')
    am.find_charge()

    print(am.dataFrame)