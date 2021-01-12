import numpy as np
import matplotlib.pyplot as plt
import csv
from scipy.optimize import curve_fit
import auxilliaries.constants as con


def plot_all_curves_pulse(directory, fname):

    """plots all the cv curves of a pulsed dissolution process"""


    first_ramp = np.loadtxt(directory + fname + '(1).txt', skiprows=1)

    dissolving = [];
    cnt = 1;
    with open(directory + fname + '_pulse.txt', 'r') as infile:
        read = csv.reader(infile, delimiter='\t')
        for line in read:
            print(line)
            if cnt % 2 == 0:
                dissolving.append(line)
            cnt += 1
    dissolving = np.asarray(dissolving)
    plating = np.loadtxt(directory + fname + '(2).txt', skiprows=1)
    cv = np.loadtxt(directory + fname + '(3).txt', skiprows=1)

    # with open(directory + fname + '_pulse.txt') as f:
    #     it = (line for line in f if line[0] != 'T' )
    #     print(it)
    #     dissolving = np.genfromtxt(it)

    fig1 = plt.figure()
    plt.plot(first_ramp[:,2],first_ramp[:,1])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig1.savefig(directory + fname + '_first_ramp'+'.png', dpi = 600, format = 'png')

    fig2 = plt.figure()
    plt.plot(dissolving[:,2],dissolving[:,1])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig2.savefig(directory + fname + '_dissolving' +'.png', dpi = 600, format = 'png')

    fig3 = plt.figure()
    plt.plot(plating[:,2],plating[:,1])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig3.savefig(directory + fname + '_plating' + '.png', dpi = 600, format = 'png')


    fig4 = plt.figure()
    plt.plot(cv[:,2],cv[:,1])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig4.savefig(directory + fname + '_cv'+'.png', dpi = 600, format = 'png')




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


    if pot_region != '':
        curve = data[:][data[:,pot]>pot_region[0]]
        curve = curve[:][curve[:,pot]<pot_region[1]]
    else:
        curve = data[:,:]

    fig1 = plt.figure()
    plt.plot(curve[:, pot], curve[:, cur])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig1.savefig(directory + savename + 'curve' + '.png', dpi=600, format='png')
    plt.close()


def plot_multiple_curves_region(directory, fname, label, pot_region=''):
    """

        :param directory: directory of the file to be plotted (data type: list of strings, same length as list fname)
        :param fname: filename of the file to be plotted (data type: list of strings, same length as list directory)
        :param label: the labels for the curve (data type: list of strings, same length as lists directory/fname)
        :param pot_region: list with 2 entries representing x min and x max of the potential (default = '')

    """

    fig = plt.figure()

    for i in range(len(directory)):

        data = np.loadtxt(directory[i] + fname[i], skiprows = 1)

        order = np.loadtxt(directory[i] + fname[i] , dtype = str, delimiter = '\t')[0,:]
        pot = int(np.argwhere(order =='WE(1).Potential (V)'))
        cur = int(np.argwhere(order =='WE(1).Current (A)'))


        if pot_region != '':
            curve = data[:][data[:,pot]>pot_region[0]]
            curve = curve[:][curve[:,pot]<pot_region[1]]
        else:
            curve = data[:,:]


        plt.plot(curve[:, pot], curve[:, cur],label = label[i])

    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    plt.legend()

    fig.savefig(directory[0] + fname[0] + '_' + str(len(directory)) + '_comparison_all.png', dpi = 600, format = 'png')
    print('finished')


def plot_all_curves_cycle(directory, fname):
    """plots all curves of a cycling dissolution process"""

    """plots all the cv curves of a pulsed dissolution process"""

    ocp = np.loadtxt(directory + fname + '.txt', skiprows=1)
    dissolving = np.loadtxt(directory + fname + '(1).txt', skiprows=1)
    # dissolving2 = np.loadtxt(directory + fname + '(2).txt', skiprows=1)
    plating = np.loadtxt(directory + fname + '(2).txt', skiprows=1)
    cv = np.loadtxt(directory + fname + '(3).txt', skiprows=1)

    # with open(directory + fname + '_pulse.txt') as f:
    #     it = (line for line in f if line[0] != 'T' )
    #     print(it)
    #     dissolving = np.genfromtxt(it)

    fig1 = plt.figure()
    plt.plot(ocp[:, 1], ocp[:, 2])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig1.savefig(directory + fname + '_ocp' + '.png', dpi=600, format='png')
    plt.close()

    fig2 = plt.figure()
    plt.plot(dissolving[:, 2], dissolving[:, 1])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig2.savefig(directory + fname + '_dissolving' + '.png', dpi=600, format='png')
    plt.close()


    fig3 = plt.figure()
    plt.plot(plating[:, 0]-plating[0,0], plating[:, 2])
    plt.xlabel('time [s]')
    plt.ylabel('current [A]')
    fig3.savefig(directory + fname + '_plating' + '.png', dpi=600, format='png')
    plt.close()


    fig4 = plt.figure()
    plt.plot(cv[:, 2], cv[:, 1])
    plt.xlabel('potential [V]')
    plt.ylabel('current [A]')
    fig4.savefig(directory + fname + '_cv' + '.png', dpi=600, format='png')
    plt.close()



def plot_multiple_curves(directory,fname,label):
    """plots multiple cv curves over one another"""

    fig = plt.figure()

    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname[i] + '.txt', skiprows=1)
        # plt.plot(cv[0:800:10,2],cv[0:800:10,1]*10**6, label = label[i], markersize = 3,mfc='none',linestyle = '')
        # plt.plot(cv[:,2],cv[:,1]*10**6, label = label[i], markersize = 1,linestyle = '')
        plt.plot(cv[:,1],cv[:,2]*10**6, label = label[i], markersize = 1,linestyle = '')
        print(label[i])
        # plt.show()
        # plt.xlim([0,1])
        # plt.ylim([0,7e-6])
        # plt.xticks([-0.5,0,0.5,1])
        # plt.yticks([0,30,60])
    plt.xlabel('Potential [V]')
    plt.ylabel('Current [$\\rm{\mu}$A]')
    plt.legend()

    fig.savefig(directory[0] + fname[0] + '_' + str(len(directory)) + 'run1_comparison_all.png', dpi = 600, format = 'png')


def tafel_analysis(directory,fname, equilibrium_potential,min, max,n,A,conc):
    cv = np.loadtxt(directory + fname + '.txt', skiprows=1)

    f = lambda x,a,b: a + b*np.log(x)
    f1 = lambda x,a,b: a *np.exp(b*x)
    print(np.argmax(cv[:,1]))
    P = cv[:np.argmax(cv[:,1]),2]
    I = cv[:np.argmax(cv[:,1]),1]
    fig, ax = plt.subplots()

    # popt, conv = curve_fit(f,I[(P>min)&(P<max)],P[(P>min)&(P<max)]-equilibrium_potential)
    popt, conv = curve_fit(f1,P[(P>min)&(P<max)]-equilibrium_potential,I[(P>min)&(P<max)])
    plt.semilogy(P-equilibrium_potential,I)
    plt.semilogy(P-equilibrium_potential, f1(P-equilibrium_potential,popt[0],popt[1]), marker = '', linestyle = '-')


    # plt.semilogx(I,P-equilibrium_potential)
    # plt.semilogx(I, f(I,popt[0],popt[1]), marker = '', linestyle = '-')
    plt.ylabel('$\log(i)$')
    plt.xlabel('$\eta$')
    k_0 = popt[0]/(n*con.faraday_constant *A*conc)
    alpha = popt[1] * con.ideal_gas_constant * con.T_room/con.faraday_constant
    textstr = '\n'.join((
        r'$i_0=%e$ A' % (popt[0]),
        r'$k_0=%e$ $\frac{1}{\rm{m}\rm{s}}$' % (k_0, ),
        r'$\alpha=%.2f$' % (alpha, )))
    props = dict(facecolor='white',edgecolor = 'white', alpha=0.5)
    ax.text(0.05, 0.95, textstr, transform=ax.transAxes, fontsize=8,color= 'grey',
            verticalalignment='top', bbox=props)
    print('i0:', popt[0], ' A')
    print('k_0: ', k_0 ,' $\\frac{1}{\\text{m}^2\\text{s}}')
    fig.savefig(directory + fname + '_tafel.png', dpi = 600, format = 'png')







def plot_area_under_peak(directory,fname,x_axis = '', savename='_area_under_peak_',cutoff = [0,0.5]):
    """plots multiple cv curves over one another"""

    area_under_curve = []
    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname[i] + '.txt', skiprows=1)
        cv1 = cv[:1000,:]
        cvp = cv1[cv1[:,2] > cutoff[0]]
        cvp = cvp[cvp[:,2]<cutoff[1]]

        area = np.sum(cvp[:,1]) * (cutoff[1] - cutoff[0])/len(cvp[:,1])
        area_under_curve.append(area)


    fig = plt.figure()

    if x_axis != '':
        plt.plot(x_axis, area_under_curve, 'o')
        plt.xlabel('Au Particle concentration with respect to normal')
    else:
        plt.plot(area_under_curve)
    fig.savefig(directory[0] + 'comparison' + '_' + str(len(directory)) + savename + '.png', dpi = 600, format = 'png')


def plot_peak_height(directory,fname,x_axis = '', savename='_peak_',cutoff = [0,0.35]):
    """plots multiple cv curves over one another"""

    peak_curve = []
    for i in range(len(directory)):

        cv = np.loadtxt(directory[i] + fname[i] + '.txt', skiprows=1)
        cv1 = cv[:1000,:]
        cvp = cv1[cv1[:,2] > cutoff[0]]
        cvp = cvp[cvp[:,2]<cutoff[1]]

        peak = np.max(cvp[:,1])#/np.max(cv1[:,1]))
        peak_curve.append(peak)


    fig = plt.figure()

    if x_axis != '':
        plt.plot(x_axis, peak_curve, 'o')
        plt.xlabel('Au Particle concentration with respect to normal')
    else:
        plt.plot(peak_curve)


    fig.savefig(directory[0] + 'comparison' + '_' + str(len(directory)) + savename + '.png', dpi = 600, format = 'png')

    return (np.asarray(peak_curve))





def analize_plating(directory,fname, cutoff = 0, x_axis = ''):
    """:param directory: list of directories
    :param fname: list of fnames
    :param cutoff: lower cutoff time
    :param x_axis: values corresponding to the x axis of the list"""


    decay = []
    initial = []
    for i in range(len(directory)):

        plating = np.loadtxt(directory[i] + fname[i] + '(2).txt', skiprows=1)
        fig = plt.figure()
        time = plating[1+cutoff:, 0]-plating[0,0]
        initial.append(plating[0,2])
        current = plating[1+cutoff:, 1]

        f_reciprocal = lambda x,a: a/(x)
        f_exponential = lambda x,a,b: a * np.exp(-b * x)
        f_tot = lambda x,a,b,c: a * np.exp(-b * x) + c/np.sqrt(x)
        f_tot_fixed = lambda x,a:  -0.00016328823* np.exp(-0.22996734157 *x) +a/x

        popt_rez, conv_rez = curve_fit(f_reciprocal, time, current,p0 = [-1])
        # popt_exp, conv_exp = curve_fit(f_exponential, time, current, p0 = [-1,0.1,0])
        # potp_tot, conv_tot = curve_fit(f_tot,time, current, p0 = [-1,1,-1])
        potp_tot, conv_tot = curve_fit(f_tot_fixed, time, current, p0=[-1])
        decay.append(popt_rez)
        # print(str(potp_tot[0]) + 'exp('+ str(-potp_tot[1]) + 'x) +' + str(potp_tot[2]) + '/x' )
        plt.plot(time[:], current[:], label = 'data')
        # plt.plot(time[:], f_tot(time[:], potp_tot[0],potp_tot[1],potp_tot[2]), alpha=0.5, label='')
        plt.plot(time[:], f_tot_fixed(time[:], potp_tot[0]), alpha=0.5, label='fixed ftot')
        # plt.plot(time[:],f_reciprocal  (time[:], popt_rez[0]), alpha = 0.5, label = 'reziprocal fit')
        # plt.plot(time[:],f_exponential (time[:], popt_exp[0], popt_exp[1], popt_exp[2]), alpha  = 0.5, label = 'exponential')
        plt.legend()
        plt.xlabel('time [s]')
        plt.ylabel('current [A]')
        # plt.show()
        plt.show()
        # fig.savefig(directory[i] + fname[i] + '_' + '_fitted_plating' + '.png', dpi=600, format='png')

    # fig2 = plt.figure()
    #
    # if x_axis != '':
    #     plt.plot(x_axis, decay)
    #     plt.xlabel('Au Particle concentration with respect to normal')
    # else:
    #     plt.plot(decay)
    #
    # plt.ylabel('decay constant')
    # fig2.savefig(directory[0] + fname[0] + '_' + str(cutoff) + '_decay_curent' + '.png', dpi = 600, format = 'png')
    #
    # fig3 = plt.figure()
    #
    # if x_axis != '':
    #     plt.plot(x_axis, initial)
    #     plt.xlabel('Au Particle concentration with respect to normal')
    # else:
    #
    #     plt.plot(initial)
    #
    #
    # plt.ylabel('initial current [A]')
    # fig3.savefig(directory[0] + fname[0] + '_' + '_initial_plating_curent' + '.png', dpi=600, format='png')


    # fig2.savefig(directory + fname + '_plating' + '.png', dpi=600, format='png')







if __name__ == '__main__':


    from auxilliaries.plotting_library import standard_figure_settings

    standard_figure_settings()
    # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB005 (Carbon electrode)\Strip 14\\',
    # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB005 (Carbon electrode)\Strip 15\\',
    directory = ['Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 30\\',
                 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 30\\',
                 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 30\\',
                 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 30\\',
                 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 30\\']
                 # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 7\\']
                 # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 3\\',
                 # 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 3\\']
    fname = ['CV_1_100mM_0.5Vs(1)',
             'CV_2_100mM_0.5Vs(1)',
             'CV_3_100mM_0.5Vs(1)',
             'CV_4_100mM_0.5Vs(1)',
             'CV_5_100mM_0.5Vs(1)'
             # 'CV_6_20mM_0.5Vs(1)'
             # 'CV_7_20mM_0.5Vs(1)',
             # 'CV_8_20mM_0.5Vs(1)',
             ]
    # #
    # #
    plot_multiple_curves(directory, fname, label=['1','2','3','4','5']) #,'7','8'])
    # #
    #
    #
    # #
    #              ]
    # #
    directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB026 (Tafel anlysis ITO)\Electrode 30\\'
    # # 'dissolution_5mM_10s_m01plating',
    # # 'dissolution_5mM_10s_m01plating',
    #
    # fname = ['CV_20mM_0.5Vs(1)',
    #          'CV_2_20mM_0.5Vs(1)',
    #          'CV_3_20mM_0.5Vs(1)',
    #          'last points'
    #          ]
    fname = 'CV_5_100mM_0.5Vs(1)'
    marker = ['o','x']
    #
    #
    # plot_multiple_curves(directory, fname, label=['1','2','3','4'])
    n=2
    A =0.015e-6
    concentration = 100e-3 * 10**3 #mol/m^3
    equilibrium_potential=0.535
    min = 0.8
    max = 1
    tafel_analysis(directory,fname, equilibrium_potential, min, max,n, A,concentration)
    # plot_plating(directory, fname)


    fname = np.array(['100x_dilution_20mMKi',
                      '10x_dilution_20mMKi',
                      '5x_dilution_20mMKi',
                      '2x_dilution_20mMKi',
                      '1x_dilution_20mMKi'])

    #
    # directory = np.array(['Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 1\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 2\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 4\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 5\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 3\\'])
    #
    # x_axis = [1 / 100, 1 / 10, 1 / 5, 1 / 2, 1]
    #
    # analize_plating(directory, fname,cutoff = 1,x_axis=x_axis)

    # for i in range(len(directory)):
    #     plot_all_curves_cycle(directory[i],fname[i])
    #

#################
    # directory = ['Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 1\\',
    #          'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 2\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 3\\',
    #          'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 5\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 6\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 8\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 10\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 11\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 12\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 13\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB009 (dose response at high Au concentration)\Strip 15\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB002 (Reliably dissolve the gold)\Strip 20\\',
    #         'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB001 (Establish procedure for assay with LFA)\Strip 8\\'
    #         ]
    #
    # fname = ['1x(3)',
    #          '1x(3)',
    #          '1x(3)',
    #          '2x(3)',
    #          '05x(3)',
    #          '05x(3)',
    #          '2x(3)',
    #          '05x(3)',
    #          '2x(3)',
    #          '2x(3)',
    #          '1x(3)',
    #          'dissolution_10mM_1to18Vno gold(3)',
    #          '1_wettedFirstTimeWith5mMKItest(3)'
    #          ]
    #
    # label = ['1x',
    #          '1x',
    #          '1x'
    #          '2x',
    #         '05x',
    #          '05x',
    #         '2x',
    #          '05x',
    #          '2x',
    #          '2x',
    #          '1x',
    #          '0x',
    #          '0x',
    #
    #          ]
    #
    # # plot_multiple_curves(directory, fname, label)
    #
    # x_axis = np.array([1,1,1,0.5,2,2,0.5,2,0.5,0.5,1,0,0])
    # gold = 1/ 50 * 5e-3 * 3.58e12
    #
    # peak_curve = plot_peak_height(directory,fname,x_axis=x_axis)
    # peak_curve = peak_curve * 10**6
    #
    # d1x = peak_curve[np.array([0,1,2,10])]
    # d2x = peak_curve[np.array([3,6,8,9])]
    # d05x = peak_curve[np.array([4,5,7])]
    # d0 = peak_curve[np.array([11,12])]
    #
    # average = [np.mean(d0),
    #            np.mean(d2x),
    #             np.mean(d1x),
    #            np.mean(d05x)]
    #
    # error =   [np.mean(d0),
    #            np.std(d2x),
    #             np.std(d1x),
    #            np.std(d05x)]
    # print(np.mean(d0))
    # print(np.mean(d05x))
    # lin = lambda x,a,b: a*x + b
    #
    #
    # fig = plt.figure()
    # x_axis = np.array([0,0.25,0.5,1])
    #
    # popt, cov = curve_fit(lin,x_axis,average)
    #
    # plt.errorbar(x_axis, average, yerr = error)
    # plt.xlabel('Concentration of AuNp [a.u.]')
    # plt.ylabel('Signal [$\\rm{\mu}$A]')
    # plt.xticks([0,0.25,0.5,1])
    # plt.yticks([0,30,60])
    # plt.savefig(directory[0] + 'comparison_errorbars_black' + '.png', dpi = 600, format = 'png')
    #
    # fig = plt.figure()
    # x_fit = np.linspace(0,1,100)
    # x_axis = np.array([0, 0.25, 0.5, 1])
    #
    # plt.plot(x_axis, average, color = 'k',linestyle = '', marker = 'o', mfc='none', markersize = 5)
    # plt.plot(x_fit, lin(x_fit, popt[0],popt[1]), linestyle = '-', marker = '', color= 'k')
    # plt.xlabel('Concentration of AuNp [a.u.]')
    # plt.ylabel('Signal [$\\rm{\mu}$A]')
    # plt.xticks([0,0.25,0.5,1])
    # plt.yticks([0,30,60])
    #
    # plt.savefig(directory[0] + 'comparison_black' + '.png', dpi = 600, format = 'png')
    #

#######################################
    # for i in range(len(directory)):
    #
    #
    #     plot_all_curves_cycle(directory[i],fname[i])

    # plot_all_curves_cycle(directory ,fname)
    #
    # fname = np.array(['100x_dilution_20mMKi(3)',
    #                   '10x_dilution_20mMKi(3)',
    #                   '5x_dilution_20mMKi(3)',
    #                   '2x_dilution_20mMKi(3)',
    #                   '1x_dilution_20mMKi(3)'])
    #
    # directory = np.array(['Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 1\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 2\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 4\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 5\\',
    #                       'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB003\Strip 3\\'])



    # directory = np.full(np.shape(fname),'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB001 (Establish procedure for assay with LFA)\Strip 12\\')
    # label = np.array(['100x', '10x', '1x', '5x', '2x'])

    # x_axis = [1/100, 1/10, 1/5, 1/2, 1]
    # plot_area_under_peak(directory,fname,x_axis)