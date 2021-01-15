from auxilliaries.plotting_library import standard_figure_settings
import numpy as np
import matplotlib.pyplot as plt
import os
from scipy.optimize import curve_fit
from data_analysis.plot_cv_data import plot_curve
import string

standard_figure_settings()

# directory = 'Z:/Experiments/Stephan_Leuch/SL_14_linearityOfConcentration/'
# names = ['02', '03', '04', '05', '06', '07', '08', '09', '10',
#          '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
#          '21', '22', '23', '24', '25', '26', '27', '28', '29', '30',
#          '31', '33', '34', '35', '36']
# names = ['31']
# names = map(str,list)



def plot_comparison_prescan(directory,fname,label):
    """plots multiple cv curves over one another"""

    fig = plt.figure()
    plt.ylim(-5, 20)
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
        half_length = int(len(cv[:, 1])/2)
        scan_end = np.argmax(cv[:half_length, 1])
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.plot(cv[:scan_end, 1], cv[:scan_end, 2]*10**6, label = label[i], markersize = 1,linestyle = '')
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
        # cv1 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv2 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv3 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.loglog(cv[:, 0], cv[:, 3], label=label[i], markersize=1, linestyle='')
        # plt.loglog(cv1[:, 0], cv1[:, 3], label=label[i], markersize=1, linestyle='')
        # plt.loglog(cv2[:, 0], cv2[:, 3], label=label[i], markersize=1, linestyle='')
        # plt.loglog(cv3[:, 0], cv3[:, 3], label=label[i], markersize=1, linestyle='')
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
    plt.legend()

    fig1.savefig(directory[0] + 'impedance_comparison_all.png', dpi=600, format='png')

    fig2 = plt.figure()

    for i in range(len(directory)):
        cv = np.loadtxt(directory[i] + fname[i], skiprows=1)
        # cv1 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv2 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # cv3 = np.loadtxt(directory[i] + fname[4*i+1], skiprows=1)
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.semilogx(cv[:, 0], cv[:, 4], label=label[i], markersize=1, linestyle='')
        # plt.semilogx(cv1[:, 0], cv1[:, 4], label=label[i], markersize=1, linestyle='')
        # plt.semilogx(cv2[:, 0], cv2[:, 4], label=label[i], markersize=1, linestyle='')
        # plt.semilogx(cv3[:, 0], cv3[:, 4], label=label[i], markersize=1, linestyle='')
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
    plt.ylim(-5, 20)

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname_scan[i], skiprows=1)
        prescan = np.loadtxt(directory[i] + fname_prescan[i], skiprows=1)
        half_length = int(len(cv[:, 1])/2)
        scan_end = np.argmax(cv[:half_length, 1])
        zero_volt_scan = np.argmin(abs(cv[:half_length, 1]))
        prescan_end = np.argmax(prescan[:half_length, 1])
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


#exp = 'SL46'
directory = r'Z:\alex_yves\Experiments\Sven Thumann\test\ST010\ST010/'
# names = ['5501', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11']
for j in range(1, 4):
    # for f in os.listdir(directory + 'Run_{}'.format(j)):
    #     names = np.arange(1, 13)
    #     label = names.astype(str)

    dir_list = []
    fname_list_prescan = []
    fname_list_scan = []
    fname_list_imp = []
    fname_list = []
    names = np.arange(1, 13)
    label = names.astype(str)
    for name in names:
        dir = directory + "Run_{}".format(j) + '\\'
        dir_list.append(dir)
        fname_list.append('cell' + str(name) + '(4).txt')
        print(len(dir_list))
        # plot_multiple_curves_region(dir_list, fname_list, label=label, pot_region=[0, 1.2])  # ,'7','8'])
        fname_list_imp.append('cell' + str(name) + '(4).txt')
    plot_comparison_impedance(dir_list, fname_list, label=label)
# names = range(1,7)
# dir_list = []
# fname_list = []
# label = names

# dir_list = []
# fname_list_prescan = []
# fname_list_scan = []
# fname_list_imp = []
#
# for name in names:
#     if name == 5:
#         continue
#
#     if name < 10:
#         name = '0' + str(name)
#
#     dir = directory + exp + '_Test_' + str(name) + '/'
#     dir_list.append(dir)
#     fname_list_prescan.append(exp + '_Test_' + str(name) + '(1).txt')
#     fname_list_scan.append(exp + '_Test_' + str(name) + '(3).txt')
#     # fname_list_imp.append(exp + '_Test_' + str(name) + '(1).txt')
#     # fname_list_imp.append(exp + '_Test_' + str(name) + '(2).txt')
#     fname_list_imp.append(exp + '_Test_' + str(name) + '(4).txt')
#     # fname_list_imp.append(exp + '_Test_' + str(name) + '(4).txt')
#
# print(len(dir_list))
# plot_comparison_prescan(dir_list, fname_list_prescan, label=label)
# plot_comparison_curve(dir_list, fname_list_scan, label=label)
# plot_comparison_impedance(dir_list, fname_list_imp, label=label)
# plot_comparison_difference(dir_list, fname_list_scan, fname_list_prescan, label=label)