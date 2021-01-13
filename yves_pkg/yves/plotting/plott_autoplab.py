from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab import Autolab_Measurement
import numpy as np
import matplotlib.pylab as plt
import pandas
am = Autolab_Measurement()


baseDir = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB062\\'

names = range(4,13)
# names = [16]

for name in names:

    directory = baseDir + 'Electrode' + str(name)+ '\\'
    fname = 'run3' + '(3).txt'

    am.add_data_measurement(directory, fname, label=str(name))



standard_figure_settings()

#am.plot_all(pot_region=[-0.6,0.3], save_name='run3')
am.plot_multiple_curves(pot_region=[-0.6,0.3], save_name='4to12')


