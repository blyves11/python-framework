from auxilliaries.plotting_library import  standard_figure_settings
import matplotlib.pylab as plt
import numpy as np

standard_figure_settings()
directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB056\\1 M KI\\'
fname = '0D.txt'
data = np.loadtxt(directory+fname)
wavelength = data[0,:]
KI = data[1,:]
Gold_KI = data[2,:]
Gold_PBS = data[3,:]


fig = plt.figure()
plt.plot(wavelength[wavelength>300],KI[wavelength>300],label = '0D KI')
plt.plot(wavelength[wavelength>300],Gold_KI[wavelength>300], label = '0D Gold_KI')
plt.plot(wavelength[wavelength>300], Gold_PBS[wavelength>300], label = '0D Gold_PBS')
plt.xlabel('wavelength [nm]')
plt.ylabel('absorption')
plt.legend()

fname = '1D.txt'
data = np.loadtxt(directory+fname)
wavelength = data[0,:]
KI = data[1,:]
Gold_KI = data[2,:]
Gold_PBS = data[3,:]
Gold = data[4,:]

plt.plot(wavelength[wavelength>300],KI[wavelength>300],label = '1D KI')
plt.plot(wavelength[wavelength>300],Gold_KI[wavelength>300], label = '1D Gold_KI')
plt.plot(wavelength[wavelength>300], Gold_PBS[wavelength>300], label = '1D Gold_PBS')
plt.plot(wavelength[wavelength>300], Gold[wavelength>300], label = 'xD Gold')
plt.xlabel('wavelength [nm]')
plt.ylabel('absorption')
plt.legend()


fig.savefig(directory+'all' + '_plot.png', format = 'png', dpi = 300)
plt.show()