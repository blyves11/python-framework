from auxilliaries.plotting_library import standard_figure_settings
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
from data_analysis.plot_cv_data import plot_curve
import string

standard_figure_settings()

exp = 'SL40'
directory = 'Z:/Experiments/Stephan_Leuch/' + exp + '/'
# names = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11']
names = range(2,8)
dir_list = []
fname_list = []
label = names

initial_guess = [1e4, 1e7, 1e-7, 1e4, 1e-9]
bounds = (0, np.inf)


def real_func(w, Rs, Rdl, Cdl, Rpo, Cpo):
    return Rs + Rdl/(w**2 * Cdl**2 * Rdl**2) + Rpo/(w**2 * Cpo**2 * Rpo**2)


def imag_func(w, Rdl, Cdl, Rpo, Cpo):
    return  w*Cdl*Rdl/(w**2 * Cdl**2 * Rdl**2) + w*Cpo*Rpo/(w**2 * Cpo**2 * Rpo**2)


def leastsq_function(params, *args):
    Rs = params[0]
    Rdl = params[1]
    Cdl = params[2]
    Rpo = params[3]
    Cpo = params[4]
    x = args[0]
    y = args[1]
    n1, n2 = args[2]

    yfit = np.empty(x.shape)
    yfit[:n1] = real_func(x[:n1], Rs, Rdl, Cdl, Rpo, Cpo)
    yfit[n1:n2] = imag_func(x[n1:n2], Rdl, Cdl, Rpo, Cpo)

    return np.log(y) - np.log(yfit)


def impedance_fit(directory, fname, savename=''):
    if savename == '':
        savename = fname

    data = np.loadtxt(directory + fname, skiprows=1)

    z_real_col = 1
    z_imag_col = 2
    freq_col = 0

    x1 = data[:, freq_col]
    x2 = data[:, freq_col]
    y1 = data[:, z_real_col]
    y2 = data[:, z_imag_col]
    n1 = len(x1)
    n2 = len(x2)
    x = np.concatenate((x1,x2))
    y = np.concatenate((y1,y2))

    params0 = initial_guess
    args = (x, y, (n1, n1 + n2))
    result = least_squares(leastsq_function, params0,bounds=bounds, args=args)
    print(result.x)
    return


for name in names:
    if name < 10:
        name = '0' + str(name)
    dir = directory + exp + '_Test_' + str(name) + '/'
    directory_exact = directory + exp + '_Test_' + str(name) + '\\'
    fname_impedance = exp + '_Test_' + str(name) + '(4).txt'
    impedance_fit(directory_exact, fname_impedance)