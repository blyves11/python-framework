from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab import Autolab_Measurement
import numpy as np
import matplotlib.pylab as plt
import pandas
am = Autolab_Measurement()


baseDir = 'Z:\\alex_yves\Experiments\Stephan_Leuch\SL_14_linearityOfConcentration\\SL14_Test_'
basename = 'SL14_Test_'
directory = []
fname = []
molarity = []
for i in range(1,37):
    if i<10:
        index = '0' + str(i)
    else:
        index = str(i)

    if i == 32 or i == 26:
        continue


    directory.append(baseDir + index + '\\')
    fname.append(basename + index + '(1).txt')

    string = np.loadtxt(baseDir + index + '\\'+ basename + index + '(4).txt',delimiter = '\t', skiprows = 1, dtype = str)

    number = ''

    for char in string[1]:
        if char.isdigit():
            number = number + char
    molarity.append(float(number))





standard_figure_settings()

for i in range(len(directory)):
    am.add_data_measurement(directory[i], fname[i])

am.find_max(cutoff=1.2)
am.plot_all()

fig = plt.figure()
plt.plot(molarity, am.dataFrame['max current'])
plt.xlabel('concentration [um]')
plt.ylabel('peak current [A]')

plt.savefig('Z:\\alex_yves\Experiments\Stephan_Leuch\SL_14_linearityOfConcentration\\all range_secondpeak.png', fomrat = 'png', dpi = 300)


fig = plt.figure()
plt.plot(molarity[:14], am.dataFrame['max current'][:14])
plt.xlabel('concentration [um]')
plt.ylabel('peak current [A]')
plt.savefig('Z:\\alex_yves\Experiments\Stephan_Leuch\SL_14_linearityOfConcentration\\asmallrange_secondpeak.png', fomrat = 'png', dpi = 300)