from auxilliaries.plotting_library import standard_figure_settings
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from data_analysis.plot_cv_data import plot_multiple_curves_region
from stephan_pkg.stephan.comparison_plots import plot_comparison_impedance
import string
import os

standard_figure_settings()

# directory = 'Z:/Experiments/Stephan_Leuch/SL_14_linearityOfConcentration/'
# names = ['02', '03', '04', '05', '06', '07', '08', '09', '10',
#          '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
#          '21', '22', '23', '24', '25', '26', '27', '28', '29', '30',
#          '31', '33', '34', '35', '36']
# names = ['31']
# names = map(str,list)

directory = r'X:\alex_yves\Experiments\Sven Thumann\test\ST010\ST010/'
#solutions = ['1', '2', '3']
#filenames = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
#subnames = ['4', '5', '6' ]

dir_list = []
fname_list = []


# define the true objective

def linear_func(x, a, b):
    return a * x + b

def exponenial_func(x, a, b, c):
    return a * np.exp(-b * x) + c


def thrd_ord_poly(x, a, b, c, d):
    return (a * x) + (b * x ** 2) + (c * x ** 3) + d


def frth_ord_poly(x, a, b, c, d, e):
    return (a * x) + (b * x ** 2) + (c * x ** 3) + (d * x ** 4) + e


def ffth_ord_poly(x, a, b, c, d, e, f):
    return (a * x) + (b * x ** 2) + (c * x ** 3) + (d * x ** 4) + (e * x ** 5) + f


def objective(x, a, b, c, d):
    return (a * np.exp(b * x)) + c * x + d


def get_conc(directory, fname):
    data = np.genfromtxt(directory + fname, dtype='str')
    concentration = data[1, len(data[1, :])-1]

    return int(concentration.strip(string.ascii_letters))


def compute_peak_area_fit(directory, fname):
    data = np.loadtxt(directory + fname, skiprows=1)

    order = np.loadtxt(directory + fname, dtype=str, delimiter='\t')[0, :]
    pot = int(np.argwhere(order == 'WE(1).Potential (V)'))
    cur = int(np.argwhere(order == 'WE(1).Current (A)'))
    # time = np.argwhere(order =='Corrected time (s)')
    # print(order)
    # if len(time) == 0:
    #
    #     time = np.argwhere(order == 'Time (s)')
    # print(time)
    # time = int(time)

    data_length = len(data[:, pot])
    start_frst_sweep = np.argmin(abs(data[:int(data_length / 2), pot] + 0.1))
    start_scnd_sweep = int(data_length / 2) + np.argmin(data[int(data_length / 2):(data_length - 100), pot])

    frst_sweep_end = np.argmax(data[:start_scnd_sweep, pot])
    frst_sweep = data[:frst_sweep_end, :]

    fit_values = np.where((frst_sweep[:, pot] >= 0) & (frst_sweep[:, pot] <= 0.8))

    x = frst_sweep[fit_values, pot][0, :]
    y = frst_sweep[fit_values, cur][0, :]

    popt, _ = curve_fit(ffth_ord_poly, x, y)
    a, b, c, d, e, f = popt  # define a sequence of inputs between the smallest and largest known inputs
    x_peak = frst_sweep[start_frst_sweep:, pot]
    # calculate the output for the range
    y_peak = ffth_ord_poly(x_peak, a, b, c, d, e, f)

    end_of_peak = 0
    i = 100
    while i < len(y_peak) - 2:
        if (y_peak[i] < y_peak[i + 1]) & (y_peak[i] < y_peak[i - 1]):
            end_of_peak = i
            break
        i += 1

    fit_values_one = np.where((frst_sweep[:, pot] >= -0.4) & (frst_sweep[:, pot] <= -0.1))
    fit_values_two = np.where(
        (frst_sweep[:, pot] >= x_peak[end_of_peak] + 0.03) & (frst_sweep[:, pot] <= x_peak[end_of_peak] + 0.13))

    x = np.concatenate((frst_sweep[fit_values_one, pot][0, :], frst_sweep[fit_values_two, pot][0, :]))
    y = np.concatenate((frst_sweep[fit_values_one, cur][0, :], frst_sweep[fit_values_two, cur][0, :]))

    popt, _ = curve_fit(objective, x, y, maxfev=50000)
    a, b, c, d = popt  # define a sequence of inputs between the smallest and largest known inputs
    x_line = frst_sweep[:, pot]
    # calculate the output for the range
    y_line = objective(x_line, a, b, c, d)

    peak_duration = (end_of_peak + 50) * 0.01  # 100 Hz measurement -> 0.01sec per value
    tot_charge = peak_duration * sum(frst_sweep[start_frst_sweep:start_frst_sweep + end_of_peak + 50, cur] - y_line[
                                                                                                             start_frst_sweep:start_frst_sweep + end_of_peak + 50])
    return tot_charge




def plot_fit_curve(directory, fname, savename=''):
    """

    :param directory: directory of the file to be plotted (data type: string)
    :param fname: filename of the file to be plotted (data type: string, with ending .txt)
    :param pot_region: list with 2 entries representing x min and x max of the potential (default = '')

    """
    if savename == '':
        savename = fname

    data = np.loadtxt(directory + fname, skiprows=1)

    order = np.loadtxt(directory + fname, dtype=str, delimiter='\t')[0, :]
    pot = int(np.argwhere(order == 'WE(1).Potential (V)'))
    cur = int(np.argwhere(order == 'WE(1).Current (A)'))
    # time = np.argwhere(order =='Corrected time (s)')
    # print(order)
    # if len(time) == 0:
    #
    #     time = np.argwhere(order == 'Time (s)')
    # print(time)
    # time = int(time)

    data_length = len(data[:, pot])
    start_frst_sweep = np.argmin(abs(data[:int(data_length / 2), pot] + 0.1))
    start_scnd_sweep = int(data_length / 2) + np.argmin(data[int(data_length / 2):(data_length - 100), pot])
    end_scnd_sweep = start_scnd_sweep + np.argmax(data[start_scnd_sweep:, pot])

    scnd_sweep = data[start_scnd_sweep:end_scnd_sweep, :]
    scnd_sweep_length = len(scnd_sweep[:, pot])

    frst_sweep_end = np.argmax(data[:start_scnd_sweep, pot])
    frst_sweep = data[:frst_sweep_end, :]
    frst_sweep_length = len(frst_sweep[:, pot])

    fit_values = np.where((frst_sweep[:, pot] >= 0) & (frst_sweep[:, pot] <= 0.8))

    x = frst_sweep[fit_values, pot][0, :]
    y = frst_sweep[fit_values, cur][0, :]

    popt, _ = curve_fit(ffth_ord_poly, x, y)
    a, b, c, d, e, f = popt  # define a sequence of inputs between the smallest and largest known inputs
    x_peak = frst_sweep[start_frst_sweep:, pot]
    # calculate the output for the range
    y_peak = ffth_ord_poly(x_peak, a, b, c, d, e, f)

    end_of_peak = 0
    i = 100
    while i < len(y_peak) - 2:
        if (y_peak[i] < y_peak[i + 1]) & (y_peak[i] < y_peak[i - 1]):
            end_of_peak = i
            break
        i += 1

    fit_values_one = np.where((frst_sweep[:, pot] >= -0.4) & (frst_sweep[:, pot] <= -0.1))
    fit_values_two = np.where(
        (frst_sweep[:, pot] >= x_peak[end_of_peak] + 0.03) & (frst_sweep[:, pot] <= x_peak[end_of_peak] + 0.13))

    x = np.concatenate((frst_sweep[fit_values_one, pot][0, :], frst_sweep[fit_values_two, pot][0, :]))
    y = np.concatenate((frst_sweep[fit_values_one, cur][0, :], frst_sweep[fit_values_two, cur][0, :]))

    popt, _ = curve_fit(objective, x, y, maxfev=50000)
    a, b, c, d = popt  # define a sequence of inputs between the smallest and largest known inputs
    x_line = frst_sweep[:, pot]
    # calculate the output for the range
    y_line = objective(x_line, a, b, c, d)

    peak_duration = (end_of_peak + 50) * 0.01  # 100 Hz measurement -> 0.01sec per value
    tot_charge = peak_duration * sum(frst_sweep[start_frst_sweep:start_frst_sweep + end_of_peak + 50, cur] - y_line[
                                                                                                     start_frst_sweep:start_frst_sweep + end_of_peak + 50])
    print(float(tot_charge*1000))
    fig1 = plt.figure()
    plt.grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
    # plt.xlim(-0.2, 0.6)

    plt.plot(frst_sweep[:, pot], frst_sweep[:, cur], '-')
    plt.fill_between(frst_sweep[start_frst_sweep:start_frst_sweep + end_of_peak + 50, pot],
                     frst_sweep[start_frst_sweep:start_frst_sweep + end_of_peak + 50, cur],
                     y_line[start_frst_sweep:start_frst_sweep + end_of_peak + 50], color='blue', alpha=0.4,
                     edgecolor='none')
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    plt.text(0, 2 * np.max(frst_sweep[:, cur]) / 3, "charge [mC]: {:.3f}".format(1000 * tot_charge), fontsize=8)
    plt.plot(x_line[y_line < np.max(frst_sweep[:, cur])], y_line[y_line < np.max(frst_sweep[:, cur])], '--',
             color='red')
    plt.fill_between(x_line[fit_values], np.max(frst_sweep[:, cur]), color='green', alpha=0.3, edgecolor='none')
    plt.fill_between(x_line[fit_values_one], np.max(frst_sweep[:, cur]), color='red', alpha=0.3, edgecolor='none')
    plt.fill_between(x_line[fit_values_two], np.max(frst_sweep[:, cur]), color='red', alpha=0.3, edgecolor='none')
    plt.plot(x_peak[(y_peak < np.max(frst_sweep[:, cur])) & (y_peak > np.min(frst_sweep[:, cur]))], y_peak[(y_peak < np.max(frst_sweep[:, cur])) & (y_peak > np.min(frst_sweep[:, cur]))], '--',
             color='green')
    plt.plot([x_peak[end_of_peak], x_peak[end_of_peak]], [0, np.max(frst_sweep[:, cur])/4], '-',
             color='black')
    fig1.savefig(directory + savename + 'curve' + '.png', dpi=600, format='png')
    # plt.show()
    plt.close()

def plot_fit_curve_square(directory, fname, savename=''):
    """

    :param directory: directory of the file to be plotted (data type: string)
    :param fname: filename of the file to be plotted (data type: string, with ending .txt)
    :param pot_region: list with 2 entries representing x min and x max of the potential (default = '')

    """
    if savename == '':
        savename = fname

    data = np.loadtxt(directory + fname, skiprows=1)

    pot = int(1)
    cur = int(4)
    # time = np.argwhere(order =='Corrected time (s)')
    # print(order)
    # if len(time) == 0:
    #
    #     time = np.argwhere(order == 'Time (s)')
    # print(time)
    # time = int(time)
    start_frst_sweep = np.argmin(abs(data[:, pot] + 0.1))

    frst_sweep = data

    end_of_peak = np.argmin(abs(frst_sweep[:, pot] - 0.3))

    fit_values_one = np.where((frst_sweep[:, pot] >= -0.6) & (frst_sweep[:, pot] <= -0.1))
    fit_values_two = np.where(
        (frst_sweep[:, pot] >= frst_sweep[end_of_peak, pot] + 0.1) & (frst_sweep[:, pot] <= frst_sweep[end_of_peak, pot] + 0.3))

    x = np.concatenate((frst_sweep[fit_values_one, pot][0, :], frst_sweep[fit_values_two, pot][0, :]))
    y = np.concatenate((frst_sweep[fit_values_one, cur][0, :], frst_sweep[fit_values_two, cur][0, :]))

    popt, _ = curve_fit(objective, x, y, maxfev=50000)
    a, b, c, d = popt  # define a sequence of inputs between the smallest and largest known inputs
    x_line = frst_sweep[:, pot]
    # calculate the output for the range
    y_line = objective(x_line, a, b, c, d)

    peak_duration = (end_of_peak) * 0.01  # 100 Hz measurement -> 0.01sec per value
    tot_charge = peak_duration * sum(frst_sweep[start_frst_sweep:end_of_peak, cur] - y_line[start_frst_sweep:end_of_peak])

    fig1 = plt.figure()
    plt.grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
    plt.ylim(-1e-6, 6e-6)

    plt.plot(frst_sweep[:, pot], frst_sweep[:, cur], '-')
    plt.fill_between(frst_sweep[start_frst_sweep:end_of_peak, pot],
                     frst_sweep[start_frst_sweep:end_of_peak, cur],
                     y_line[start_frst_sweep:end_of_peak], color='blue', alpha=0.4,
                     edgecolor='none')
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')

    plt.text(0, 2 * np.max(frst_sweep[:, cur]) / 3, "charge [mC]: {:.3f}".format(1000 * tot_charge), fontsize=8)
    plt.plot(x_line[y_line < np.max(frst_sweep[:, cur])], y_line[y_line < np.max(frst_sweep[:, cur])], '--',
             color='red')
    plt.fill_between(x_line[fit_values_one], np.max(frst_sweep[:, cur]), color='red', alpha=0.3, edgecolor='none')
    plt.fill_between(x_line[fit_values_two], np.max(frst_sweep[:, cur]), color='red', alpha=0.3, edgecolor='none')
    plt.plot([frst_sweep[end_of_peak, pot], frst_sweep[end_of_peak, pot]], [0, np.max(frst_sweep[:, cur])/4], '-',
             color='black')
    fig1.savefig(directory + savename + 'curve' + '.png', dpi=600, format='png')
    # plt.show()
    plt.close()

i = 0

#peaks = np.zeros((len(solutions),2))

#for name in filenames:
    #for solution in solutions:
        #for subname in subnames:

#directory_exact =
#fname_scan =
            #fname_prescan = 'SL16_Test_' + name + '(1).txt'
            #fname_conc = 'SL16_Test_' + name + '(5).txt'
#plot_fit_curve(directory_exact, fname_scan)

            #plot_curve(directory_exact, fname_prescan, pot_region=[-1, 1.2])
            #peaks[i,0] = compute_peak_area_fit(directory_exact, fname_scan)
            #peaks[i,1] = get_conc(directory_exact, fname_conc)
            #i += 1

# fig1 = plt.figure()
# plt.plot(peaks[:, 1], peaks[:, 0])
# fig1.savefig(directory + 'areas' + '.png', dpi=600, format='png')
# plt.close()
#

"""comparison"""


for j in range(1, 4):

    for f in os.listdir(directory + 'Run_{}'.format(j)):
        names = np.arange(1, 13)
        label = names.astype(str)
    dir_list = []
    fname_list = []
    fname_list1 = []
    for name in names:
        dir = directory + "Run_{}".format(j) + '\\'
        dir_list.append(dir)
        fname_list.append('cell' + str(name) + '(3).txt')
        fname_list1.append('cell' + str(name) + '(4).txt')
        print(len(dir_list))
    plot_multiple_curves_region(dir_list, fname_list, label=label, pot_region=[0, 1.2])  # ,'7','8'])
    plot_comparison_impedance(dir_list, fname_list1, label=label)