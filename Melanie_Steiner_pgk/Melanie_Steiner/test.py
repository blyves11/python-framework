import numpy as np
from pathlib import Path

from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab2 import Autolab_Measurement



am = Autolab_Measurement()
directory = r'C:\Users\smela\Documents\ETH\10. Semester\Hemetron-Confidential\Measurements\MS001 no lid yet added\Strip1\\'

path_to_measurements = Path('C:/Users/smela/Documents/ETH/10. Semester/Hemetron-Confidential/Measurements')
path_to_measurements = Path('C:/Users/smela/Documents/ETH/10. Semester/Hemetron-Confidential/Measurements')

standard_figure_settings()
experiment_counter = 0

for experiment in path_to_measurements.iterdir():
    if experiment.is_dir():
        for folder in experiment.iterdir():
            print(folder.stem)
            print(str(folder))
            #temp_folder_name = folder.stem.to_string
            am.add_data_prescan(str(folder)+'\\', 'measurement(1).txt', str(experiment_counter))
            am.add_data_impedance(str(folder)+'\\', 'measurement(4).txt', str(experiment_counter))
            am.add_data_measurement(str(folder)+'\\', 'measurement(3).txt', str(experiment_counter))
            # am.substract_prescans()

            experiment_counter += 1

    else:
        continue
am.plot_all_measurements(save_name='test_all')
am.plot_multiple_measurements(x='measurement_up_potential', y='measurement_up_current',
                              x_axis_label='potential [V]', y_axis_label='current [A]',
                              pot_region='', save_name='this test', index_list='')
am.plot_multiple_measurements_impedance(x='impdance_frequency', y='impedance_magnitude',
                                        x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
                                        pot_region='', save_name='this test impedance', index_list='')

fname = 'cell'



# am.plot_all_measurements(save_name= 'test0', x = 'prescan_up_potential', y='prescan_up_current')
# am.substract_prescans()
# am.plot_all_measurements(save_name= 'test', x = 'substracted_prescan_potential', y='substracted_prescan_current')
# am.plot_all_measurements_impedance(save_name='Impedance plot', x='impdance_frequency', y='impedance_magnitude')

#am.plot_multiple_measurements(save_name='Multiple Curves Plot', pot_region=[0, 0.5])
#
# x='measurement_up_potential', y='measurement_up_current',
#                               x_axis_label='potential [V]', y_axis_label='current [A]',
#                               pot_region='', save_name='Multiple Curves Plot', index_list='')
# am.plot_multiple_measurements_impedance(x='impdance_frequency', y='impedance_magnitude',
#                                         x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
#                                         pot_region='', save_name='Multiple Impedances Plot', index_list='')

am.add_data_prescan(directory, 'measurement(1).txt', 'MS001')
am.add_data_impedance(directory, 'measurement(4).txt', 'MS001')
am.add_data_measurement(directory, 'measurement(3).txt', 'MS001')

#am.plot_all_measurements(save_name= 'test0', x = 'prescan_up_potential', y='prescan_up_current')

#am.plot_all_measurements(save_name= 'test', x = 'substracted_prescan_potential', y='substracted_prescan_current')
am.plot_all_measurements_impedance(save_name= 'all_Impedance plot', x = 'impdance_frequency', y='impedance_magnitude')
am.plot_all_measurements(save_name= 'all_measurements')
