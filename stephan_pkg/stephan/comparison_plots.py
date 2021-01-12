from auxilliaries.plotting_library import standard_figure_settings
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from data_analysis.plot_cv_data import plot_curve
import string

standard_figure_settings()


def plot_comparison_prescan(directory,fname,label):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(-2, 5)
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


def plot_comparison_curve(directory,fname,label):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(-2, 5)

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


def plot_comparison_difference(directory,fname_scan,fname_prescan, label):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(-2, 5)

    peaks = np.zeros(len(directory))

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname_scan[i], skiprows=1)
        prescan = np.loadtxt(directory[i] + fname_prescan[i], skiprows=1)
        half_length = int(len(cv[:, 1])/2)
        scan_end = np.argmax(cv[:half_length, 1])
        zero_volt_scan = np.argmin(abs(cv[:half_length, 1]))
        prescan_end = np.argmax(prescan[:half_length, 1])

        peaks[i] =  max(cv[zero_volt_scan:(zero_volt_scan+prescan_end), 2] - prescan[:prescan_end, 1])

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

    plt.text(0, np.max(peaks)*10**6 + 0.5, "mean: {:0.4f}e-6".format(np.mean(peaks)*1000000), fontsize=8)
    plt.text(0.4, np.max(peaks)*10**6 + 0.5, "std: {:0.4f}e-6".format(np.std(peaks)*1000000), fontsize=8)
    plt.text(0.4, np.max(peaks)*10**6, "coeff: {:0.4f}".format(np.std(peaks)/np.mean(peaks)), fontsize=8)
    print("mean: " + str(np.mean(peaks)))
    print("deviation: " + str(np.std(peaks)))

    fig.savefig(directory[0] + 'comparison_difference_all.png', dpi = 600, format = 'png')


# for name in names:
#     directory_exact = directory + 'SL29_Test_' + name + '\\'
#     fname_prescan = 'SL29_Test_' + name + '(1).txt'
#     fname_scan = 'SL29_Test_' + name + '(3).txt'
#     fname_conc = 'SL29_Test_' + name + '(5).txt'
#     plot_comparison_curve(directory_exact, fname_prescan)
#     # peaks[i,0] = compute_peak_area_fit(directory_exact, fname_scan)
#     # peaks[i,1] = get_conc(directory_exact, fname_conc)
#     # i += 1


exp = 'SL40'
appendix = ''
directory = 'Z:/Experiments/Stephan_Leuch/' + exp + appendix + '/'
# names = ['5501', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11']
names = range(2,13)
dir_list = []
fname_list = []
label = names

dir_list = []
fname_list_prescan = []
fname_list_scan = []
fname_list_imp = []

for name in names:
    if name == 100:
        continue

    if name < 10:
        name = '0' + str(name)

    dir = directory + exp + '_Test_' + str(name) + '/'
    dir_list.append(dir)
    fname_list_prescan.append(exp + '_Test_' + str(name) + '(1).txt')
    fname_list_scan.append(exp + '_Test_' + str(name) + '(3).txt')
    fname_list_imp.append(exp + '_Test_' + str(name) + '(4).txt')

    # fname_list_imp.append(exp + '_Test_' + str(name) + '(1).txt')
    # fname_list_scan.append(exp + '_Test_' + str(name) + '(2).txt')
    # fname_list_imp.append(exp + '_Test_' + str(name) + '(3).txt')
    # fname_list_scan.append(exp + '_Test_' + str(name) + '(4).txt')
    # fname_list_imp.append(exp + '_Test_' + str(name) + '(5).txt')
    # fname_list_scan.append(exp + '_Test_' + str(name) + '(6).txt')
    # fname_list_imp.append(exp + '_Test_' + str(name) + '(7).txt')
    # fname_list_scan.append(exp + '_Test_' + str(name) + '(8).txt')

print(len(dir_list))
plot_comparison_prescan(dir_list, fname_list_prescan, label=label)
plot_comparison_curve(dir_list, fname_list_scan, label=label)
plot_comparison_impedance(dir_list, fname_list_imp, label=label)
plot_comparison_difference(dir_list, fname_list_scan, fname_list_prescan, label=label)