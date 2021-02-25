from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab2 import Autolab_Measurement
import numpy as np
import matplotlib.pylab as plt
import pandas


am = Autolab_Measurement()


baseDir = r'Z:\alex_yves\Experiments_confidential\Sven Thumann\ST012\Run 22\Cell_1\\'


#names = range(1,13)
names = [1]
dir_list = []
fname_list = []
label = []
for i in range(1,31):


    #directory = baseDir + 'Cell_' + str(name)+ '\\'
    fname = 'run' + str(i) + '(2).txt'
    #fname_imp = 'run1' + '(4).txt'
    dir_list.append(baseDir)
    #fname_list.append(fname_imp)
    label.append(str(i))

    am.add_data_measurement(baseDir, fname, str(i))
    #am.add_data_impedance(directory, fname_imp, str(name))

standard_figure_settings()

am.plot_multiple_measurements(x = 'measurement_up_potential', y ='measurement_up_current',
                                x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                                pot_region = [0,0.5], save_name ='Multiple Curves Plot Run 19 ', index_list = '')
#am.plot_multiple_measurements_impedance(x='impedance_frequency', y='impedance_magnitude',
                                #x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
                                #pot_region='', save_name='Multiple Impedances Plot ', index_list='')

max = am.find_max()
std = np.std(max)
mean = np.mean(max)
cv = std/mean
print('max',max)
print('mean',mean)
print('std',std)
print('coeficient of variation',cv)
x=list(range(1, 31))
plt.plot(x, max)
plt.show()