from auxilliaries.plotting_library import standard_figure_settings
from auxilliaries.SL_plotting_library import SL_figure_settings
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from data_analysis.plot_cv_data import plot_curve
import string

standard_figure_settings()


def plot_comparison_prescan(directory,fname,label,region = [-5,20]):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(region[0], region[1])
    plt.xlim(-1.1, 1.3)

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)
        half_length = int(len(cv[:, 2])/2)
        scan_end = np.argmax(cv[:half_length, 2])
        prescan_end = np.argmax(cv[:half_length, 1])
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.plot(cv[:prescan_end, 2], cv[:prescan_end, 1]*10**6, label = label[i], markersize = 1,linestyle = '')
        print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('Potential [V]')
    plt.ylabel('Current [$\\rm{\mu}$A]')
    plt.legend()

    fig.savefig(directory[0] + 'prescan_comparison_all.png', dpi = 600, format = 'png')


def plot_comparison_curve(directory,fname,label, region = [-5,20]):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(region[0], region[1])

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)

        # cv1 = np.loadtxt(directory[i] + fname[4*i], skiprows=1)
        # cv2 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv3 = np.loadtxt(directory[i] + fname[4*i+2], skiprows=1)
        # cv4 = np.loadtxt(directory[i] + fname[4*i+3], skiprows=1)

        half_length = int(len(cv[:, 1])/2)
        scan_end = np.argmax(cv[:half_length, 1])
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.plot(cv[:scan_end, 1], cv[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')

        # plt.plot(cv1[:scan_end, 1], cv1[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
        # plt.plot(cv2[:scan_end, 1], cv2[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
        # plt.plot(cv3[:scan_end, 1], cv3[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
        # plt.plot(cv4[:scan_end, 1], cv4[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')

        print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('Potential [V]')
    plt.ylabel('Current [$\\rm{\mu}$A]')
    plt.legend()

    fig.savefig(directory[0] + 'comparison_all.png', dpi = 600, format = 'png')


def plot_single_scan(directory,fname,label, region = [-5,20]):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(region[0], region[1])

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)

        # cv1 = np.loadtxt(directory[i] + fname[4*i], skiprows=1)
        # cv2 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv3 = np.loadtxt(directory[i] + fname[4*i+2], skiprows=1)
        # cv4 = np.loadtxt(directory[i] + fname[4*i+3], skiprows=1)

        half_length = int(len(cv[:, 1])/2)
        scan_end = np.argmin(cv[half_length:, 1])
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.plot(cv[:, 1], cv[:, 2]*10**6, label = label[i], markersize = 1,linestyle = '')

        # plt.plot(cv1[:scan_end, 1], cv1[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
        # plt.plot(cv2[:scan_end, 1], cv2[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
        # plt.plot(cv3[:scan_end, 1], cv3[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
        # plt.plot(cv4[:scan_end, 1], cv4[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')

        print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('Potential [V]')
    plt.ylabel('Current [$\\rm{\mu}$A]')
    plt.legend()

    fig.savefig(directory[0] + 'single_scan.png', dpi = 600, format = 'png')

def plot_comparison_impedance(directory, fname, label):
    """plots multiple cv curves over one another"""

    fig1 = plt.figure()

    for i in range(len(directory)):
        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)

        # cv1 = np.loadtxt(directory[i] + fname[4*i], skiprows=1)
        # cv2 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv3 = np.loadtxt(directory[i] + fname[4*i+2], skiprows=1)
        # cv4 = np.loadtxt(directory[i] + fname[4*i+3], skiprows=1)

        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.loglog(cv[:, 0], cv[:, 3], label=label[i], markersize=1, linestyle='')

        # plt.loglog(cv1[:, 0], cv1[:, 3], label=label[i], markersize=1, linestyle='')
        # plt.loglog(cv2[:, 0], cv2[:, 3], label=label[i], markersize=1, linestyle='')
        # plt.loglog(cv3[:, 0], cv3[:, 3], label=label[i], markersize=1, linestyle='')
        # plt.loglog(cv4[:, 0], cv4[:, 3], label=label[i], markersize=1, linestyle='')

        plt.xlim(6e-2, 1e5)
        plt.ylim(1e3, 2e7)
        print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('freq [Hz]')
    plt.ylabel('Z [Ohm]')
    # plt.legend()

    fig1.savefig(directory[0] + 'impedance_comparison_all.png', dpi=600, format='png')

    fig2 = plt.figure()

    for i in range(len(directory)):
        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)

        # cv1 = np.loadtxt(directory[i] + fname[4*i], skiprows=1)
        # cv2 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv3 = np.loadtxt(directory[i] + fname[4*i+2], skiprows=1)
        # cv4 = np.loadtxt(directory[i] + fname[4*i+3], skiprows=1)

        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.semilogx(cv[:, 0], cv[:, 4], label=label[i], markersize=1, linestyle='')

        # plt.semilogx(cv1[:, 0], cv1[:, 4], label=label[i], markersize=1, linestyle='')
        # plt.semilogx(cv2[:, 0], cv2[:, 4], label=label[i], markersize=1, linestyle='')
        # plt.semilogx(cv3[:, 0], cv3[:, 4], label=label[i], markersize=1, linestyle='')
        # plt.semilogx(cv4[:, 0], cv4[:, 4], label=label[i], markersize=1, linestyle='')

        plt.xlim(6e-2, 1e5)
        plt.ylim(0, 90)
        # print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('freq [Hz]')
    plt.ylabel('-Phase [deg]')
    plt.legend()

    fig2.savefig(directory[0] + 'phase_comparison_all.png', dpi=600, format='png')


def plot_comparison_difference(directory,fname_scan,fname_prescan, label, region = [-5,20], peak_volt_lim = 0.6):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(region[0], region[1])

    peaks = np.zeros(len(directory))

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname_scan[i], skiprows=1)
        prescan = np.loadtxt(directory[i] + fname_prescan[i], skiprows=1)
        half_length = int(len(cv[:, 1])/2)
        scan_end = np.argmax(cv[:half_length, 1])
        zero_volt_scan = np.argmin(abs(cv[:half_length, 1]))
        prescan_end = np.argmin(abs(prescan[:, 2]-peak_volt_lim))

        peaks[i] =  max(cv[zero_volt_scan:(zero_volt_scan+prescan_end), 2] - prescan[:prescan_end, 1])
        print(str(peaks[i]))

        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.plot(cv[zero_volt_scan:(zero_volt_scan+prescan_end), 1], (cv[zero_volt_scan:(zero_volt_scan+prescan_end), 2] - prescan[:prescan_end, 1])*10**6, label = label[i], markersize = 1,linestyle = '')
        # print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('Potential [V]')
    plt.ylabel('Current [$\\rm{\mu}$A]')
    plt.legend()

    plt.text(0.4, region[1]*0.8, "mean: {:0.4f}e-6".format(np.mean(peaks)*1000000), fontsize=8)
    plt.text(0.4, region[1]*0.7, "std: {:0.4f}e-6".format(np.std(peaks)*1000000), fontsize=8)
    plt.text(0.4, region[1]*0.6, "coeff: {:0.4f}".format(np.std(peaks)/np.mean(peaks)), fontsize=8)
    print("mean: " + str(np.mean(peaks)))
    print("deviation: " + str(np.std(peaks)))

    fig.savefig(directory[0] + 'comparison_difference_all.png', dpi = 600, format = 'png')




sqrt_2pi = 2.5066
def objective(x, a, b, c, d, e, omega, mu):
    return (a * np.exp(b * x)) + c * x + d + \
           (e / omega / sqrt_2pi) * np.exp(-((x - mu) / omega) ** 2 / 2)


def gauss(x, e, omega, mu):
    return (e / omega / sqrt_2pi) * np.exp(-((x - mu) / omega) ** 2 / 2)

def gauss_fit_curve(directory, fname_scan, label, region = [-0.5,5]):
    """tries to find an appropriate fit and compute the peak and area values"""

    e_values = np.zeros(len(directory))

    fig1 = plt.figure()
    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname_scan[i], skiprows=1)

        half_length = int(len(cv[:, 1])/2)
        scan_start = np.argmin(abs(cv[:half_length, 1] + 0.2))
        scan_max = np.argmax(cv[:half_length, 1])
        scan_end = np.argmin(abs(cv[:scan_max, 1] - 0.8))

        x = cv[scan_start:scan_end, 1]
        y = cv[scan_start:scan_end, 2]

        my_bounds = ((-np.inf,-np.inf,-np.inf,-np.inf,-np.inf,0,0),(np.inf,np.inf,np.inf,np.inf,np.inf,0.2,0.4))

        popt, _ = curve_fit(objective, x, y, maxfev=50000, bounds = my_bounds)
        a, b, c, d, e, omega, mu = popt  # define a sequence of inputs between the smallest and largest known inputs
        x_line = x
        # calculate the output for the range
        y_line = objective(x_line, a, b, c, d, e, omega, mu)

        print("e " + str(fname_scan[i]) + ":" + str(e))
        e_values[i] = e;

        y_gauss = gauss(x_line, e, omega, mu)

        plt.ylim(region[0], region[1])

        # plt.xlim(-0.2, 0.6)
        plt.plot(x, y*1000000, '-')
        plt.plot(x_line, y_line*1000000, '--', color='red')
        # plt.plot(x_line, y_gauss*1000000, '--', color='blue')

    plt.grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
    plt.xlabel('potential [V]')
    plt.ylabel('current [uA]')


    plt.text(0.4, region[1]*0.8, "mean: {:0.4f}e-6".format(np.mean(e_values)*1000000), fontsize=8)
    plt.text(0.4, region[1]*0.7, "std: {:0.4f}e-6".format(np.std(e_values)*1000000), fontsize=8)
    plt.text(0.4, region[1]*0.6, "coeff: {:0.4f}".format(np.std(e_values)/np.mean(e_values)), fontsize=8)

    fig1.savefig(directory[0] + 'all_gauss_fit' + '.png', dpi=600, format='png')
    # plt.show()
    plt.close()

def plot_single_impedance(directory, fname, label):
    """plots multiple cv curves over one another"""

    SL_figure_settings(figsize_x=8.5, figsize_y=5)

    fig1, ax1 = plt.subplots()
    plt.grid()
    ax1.set_xlim([1e-1, 1e5])
    ax1.set_xlabel('frequency [Hz]')
    ax1.set_ylim([1e1, 1e7])
    ax1.xaxis.grid(True, which='minor')
    ax1.set_yticks([1e1, 1e3, 1e5, 1e7])
    ax1.set_ylabel('Z [Ohm]')

    for i in range(len(directory)):
        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)

        ax1.loglog(cv[:, 0], cv[:, 3], label=label[i], markersize=1, linestyle='', color='black')

        print(label[i])

    ax2 = ax1.twinx()
    ax2.set_ylim([-90, 0])
    ax2.set_ylabel('Phase [deg]')
    ax2.set_yticks([-90, -60, -30, 0])
    ax2.tick_params(axis='y', labelcolor='grey')

    for i in range(len(directory)):
        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)

        ax2.semilogx(cv[:, 0], -cv[:, 4], label=label[i], markersize=1, linestyle='', color='grey')

    fig1.tight_layout()

    fig1.savefig(directory[0] + 'phase_comparison_all.png', dpi=600, format='png')


# for name in names:
#     directory_exact = directory + 'SL29_Test_' + name + '\\'
#     fname_prescan = 'SL29_Test_' + name + '(1).txt'
#     fname_scan = 'SL29_Test_' + name + '(3).txt'
#     fname_conc = 'SL29_Test_' + name + '(5).txt'
#     plot_comparison_curve(directory_exact, fname_prescan)
#     # peaks[i,0] = compute_peak_area_fit(directory_exact, fname_scan)
#     # peaks[i,1] = get_conc(directory_exact, fname_conc)
#     # i += 1


exp = 'SL51'
appendix = ''
# directory = 'Z:/Experiments_confidential/Stephan_Leuch/' + exp + appendix + '/'
directory = 'Z:/Experiments_confidential/Carina Fuss/master_project/CF001/Autolab Data/Strip0'
# names = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11']
names = range(0,6)
dir_list = []
fname_list = []
label = names

dir_list = []
fname_list_prescan = []
fname_list_scan = []
fname_list_imp = []
plot_region = [-5,50]

for name in names:
    if name == 13:
        continue

    if name == 16:
        continue

    if name == 12:
        continue

    if name < 10:
        name = '0' + str(name)

    dir = directory + exp + '_Test_' + str(name) + '/'
    dir_list.append(dir)
    # fname_list_prescan.append(exp + '_Test_' + str(name) + '(1).txt')
    fname_list_scan.append('measurement' + str(name) + '(3).txt')
    fname_list_imp.append('_Test_' + str(name) + '(4).txt')

print(len(dir_list))
# plot_comparison_prescan(dir_list, fname_list_prescan, label=label,region=plot_region)
plot_comparison_curve(dir_list, fname_list_scan, label=label,region=plot_region)
# plot_single_scan(dir_list, fname_list_scan, label=label,region=plot_region)
# gauss_fit_curve(dir_list, fname_list_scan, label=label,region=plot_region)
# plot_single_impedance(dir_list, fname_list_imp, label=label)
# plot_comparison_difference(dir_list, fname_list_scan, fname_list_prescan, label=label,region=plot_region, peak_volt_lim=0.3)