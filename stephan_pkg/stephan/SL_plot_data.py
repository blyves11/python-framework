import numpy as np
import matplotlib.pyplot as plt
import csv
from scipy.optimize import curve_fit
import auxilliaries.constants as con



def plot_curve(directory, fname, pot_region='',savename = ''):
    """

    :param directory: directory of the file to be plotted (data type: string)
    :param fname: filename of the file to be plotted (data type: string, with ending .txt)
    :param pot_region: list with 2 entries representing x min and x max of the potential (default = '')

    """
    if savename == '':
        savename = fname



    data = np.loadtxt(directory + fname, skiprows = 1)

    order = np.loadtxt(directory + fname, dtype = str, delimiter = '\t')[0,:]
    pot = int(np.argwhere(order =='WE(1).Potential (V)'))
    cur = int(np.argwhere(order =='WE(1).Current (A)'))
    # time = np.argwhere(order =='Corrected time (s)')
    # print(order)
    # if len(time) == 0:
    #
    #     time = np.argwhere(order == 'Time (s)')
    # print(time)
    # time = int(time)

    data_length = len(data[:, pot])
    start_frst_sweep = np.argmin(abs(data[:int(data_length/2), pot]))
    start_scnd_sweep = int(data_length/2) + np.argmin(data[int(data_length/2):, pot])
    end_scnd_sweep = start_scnd_sweep + np.argmax(data[start_scnd_sweep:, pot])

    scnd_sweep = data[start_scnd_sweep:end_scnd_sweep, :]
    scnd_sweep_length = len(scnd_sweep[:, pot])

    frst_sweep = data[start_frst_sweep:start_frst_sweep+scnd_sweep_length, :]
    frst_sweep_length = len(frst_sweep[:, pot])


    if pot_region != '':
        curve = data[:][data[:, pot] > pot_region[0]]
        curve = curve[:][curve[:, pot] < pot_region[1]]
    else:
        curve = data[:, :]

    fig1 = plt.figure()
    plt.plot(curve[:, pot], curve[:, cur])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig1.savefig(directory + savename + 'curve' + '.png', dpi=600, format='png')
    plt.close()
