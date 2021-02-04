from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.plot_cv_data import plot_multiple_curves_region
from data_analysis.plot_cv_data import plot_curve
from plotting_library_carina import standard_figure_settings_carina
import numpy as np
import matplotlib.pyplot as plt

from data_analysis import autolab

def plot_old():
    standard_figure_settings_carina(8.5, 5.5)


    directory = 'W:\\alex_yves\Experiments\Carina Fuss\CF004\Autolab data\Strip4\\'

    # plot prescan
    # fname = 'measurement(1).txt'
    # plot_curve(directory, fname)

    # plot the three cyclic voltammetry scans
    fname = 'measurement(3).txt'
    # pot_region = [0.8, 1]
    # plot_curve(directory, fname, pot_region)
    plot_curve(directory, fname)



def plot_cv():
    am = autolab.Autolab_Measurement()


    directory = ['W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip22\\',
                 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip23\\',
                 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip24\\',
                 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip25\\',
                 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip26\\']

    fname = ['measurement(3).txt',
             'measurement(3).txt',
             'measurement(3).txt',
             'measurement(3).txt',
             'measurement(3).txt']

    #labels = ['22', '23', '24', '25', '26']


    '''
    directory = ['W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip16\\',
                 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip17\\',
                 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab Data\Strip18\\']
    
    fname = ['measurement(3).txt',
             'measurement(3).txt',
             'measurement(3).txt']
    
    labels = ['16', '17', '18']
    '''


    standard_figure_settings_carina(8.5, 5.5)

    for i in range(len(directory)):
        #am.add_data(directory[i], fname[i], label=labels[i])
        am.add_data(directory[i], fname[i])

    #am.plot_all(pot_region=[0,0.5])
    #am.plot_multiple_curves(pot_region=[0,0.5], save_name = 'test')
    am.plot_multiple_curves(pot_region=[-0.5,2], save_name = 'test5')
    #am.find_charge()

    #print(am.dataFrame)




# plot plating current
def plot_plating_current():
    directory = 'W:\\alex_yves\Experiments\Carina Fuss\CF009\Autolab data\Strip23\\'
    fname = 'measurement(2).txt'
    savename = 'dip2'

    data = np.loadtxt(directory + fname, skiprows = 1)

    order = np.loadtxt(directory + fname, dtype = str, delimiter = '\t')[0,:]
    #time = int(np.argwhere(order =='Time (s)'))
    cur = int(np.argwhere(order =='WE(1).Current (A)'))

    time_values = data[:,0]
    current = data[:,cur]

    #print(time_values)
    #print(current)

    standard_figure_settings_carina()
    plt.rcParams.update({'font.size': 5})

    fig1 = plt.figure()
    plt.plot(time_values, current, 'b.', markersize=0.5)
    plt.xlabel('time [s]')
    plt.ylabel('current [A]')
    plt.show()
    fig1.savefig(directory + savename + '_curve' + '.png', dpi=600, format='png')
    #plt.close()


if __name__ == '__main__':
    #plot_cv()
    plot_plating_current()