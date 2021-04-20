from pathlib import Path

from auxilliaries.plotting_library import standard_figure_settings
from sven_pkg.sven.autolab2 import Autolab_Measurement



am = Autolab_Measurement()
directory = r'C:\Users\smela\Documents\ETH\10. Semester\Hemetron-Confidential\Measurements\MS001 no lid yet added\Strip1\\'

path_to_measurements = Path('C:/Users/smela/Documents/ETH/10. Semester/Hemetron-Confidential/Measurements')


standard_figure_settings()


for experiment in path_to_measurements.iterdir():
    if experiment.is_dir() and (experiment.match("MS016*")):
        for folder in experiment.iterdir():
            if folder.match("S1_old_strip_WDOL"):
                continue

            elif(folder.match('S*')):
                print(folder.stem)
                print(str(folder))
                am.add_data_prescan(str(folder)+'\\', 'measurement(1).txt', str(folder.stem))
                am.add_data_impedance(str(folder)+'\\', 'measurement(4).txt', str(folder.stem))
                am.add_data_measurement(str(folder)+'\\', 'measurement(3).txt', str(folder.stem))
                # am.substract_prescans()
            #
            # elif (folder.match('2WE*')):
            #     print(folder.stem)
            #     print(str(folder))
            #     # am.add_data_prescan(str(folder)+'\\', 'measurement(1).txt', str(folder.stem))
            #     am.add_data_impedance(str(folder) + '\\', 'measurement(3).txt', str(folder.stem))
            #     am.add_data_measurement(str(folder) + '\\', 'measurement(2).txt', str(folder.stem))

            else:
                continue
    else:
        continue

c_list = ['C0','C0','C0','C1','C2']
# am.plot_all_measurements_impedance(save_name= 'Impedance plot', x = 'impdance_frequency', y='impedance_magnitude')
# am.plot_all_measurements(save_name= 'measurements')
am.plot_multiple_measurements(x='measurement_up_potential', y='measurement_up_current',
                              x_axis_label='potential [V]', y_axis_label='current [A]',
                              pot_region=[-0.6, 0.3], save_name='Measurement_comparison_MS016_zoom_impedance_cleared', index_list= [0,1,2,6,7, 8, 9, 10], )
# am.plot_multiple_measurements_impedance(x='impdance_frequency', y='impedance_magnitude',
#                                         x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
#                                         pot_region='', save_name='Impedance_comparison_MS016' )






