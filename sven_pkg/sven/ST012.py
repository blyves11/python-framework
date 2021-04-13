from sven_pkg.sven import sven_figure_settings
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
import numpy as np


am = Autolab_Measurement()


baseDir = r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST018\300mM\Cell_1\\'


#names = range(1,13)
names = []
dir_list = []
fname_list = []
label = []
for i in range(1,7):

    #directory = baseDir + 'Cell_' + str(name)+ '\\'
    fname = 'run' + str(i) + '(3).txt'
    #fname_imp = 'run' + str(i) + '(4).txt'
    dir_list.append(baseDir)
    #fname_list.append(fname_imp)
    label.append(label)

    am.add_data_measurement(baseDir, fname, str(i))

    #am.add_data_impedance(baseDir, fname_imp, str(i))


sven_figure_settings.sven_figure_settings()
am.plot_multiple_measurements(x = 'measurement_up_potential', y ='measurement_up_current',
                               x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                                pot_region = [-0.5,0.5], save_name ='Multiple Curves Plot 300mM', index_list = '')
#am.plot_multiple_measurements_impedance(x='impedance_frequency', y='impedance_magnitude',
                                #x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
                                #pot_region='', save_name='Multiple Impedances Plot ', index_list='')

charge = am.get_charge_F12()
check_fit = am.plot_fits()
max = am.find_max()
std = np.std(max)
mean = np.mean(max)
cv = std/mean
print('max',max)
print('mean',mean)
print('std',std)
print('coeficient of variation',cv)
x=list(range(1,4))
sven_figure_settings.sven_figure_settings(figsize_x=8.5, figsize_y=8.5 / 2)
#plt.plot(x, max)
#plt.yticks([0,0.5e-5,1e-5,1.5e-5])
#plt.show()