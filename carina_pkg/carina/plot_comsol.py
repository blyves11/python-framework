import csv
import matplotlib.pyplot as plt
import numpy as np

directory = 'C:/Users/Carina/Desktop/comsol_plots/'

def read_file_csv(filepath, del_lines):
    result = []
    with open(filepath, newline='') as csvfile:
        reader = csv.reader(csvfile, delimiter=',')
        for row in reader:
            result.append(row)
            # print(', '.join(row))

    del result[0:del_lines]
    result = np.array(result)
    result = result.astype(np.float)
    return result


def plot_gold_concentration():
    """
    plots the concentration of the dissolved/solid gold over time (at the probed point)
    :return: nothing
    """

    #filename = 'conc_point_20mM.csv'
    #folder = 'images_surface/concentrations_at_point/'

    filename = 'conc_point_1mm.csv'
    folder = 'membrane_thickness/1mm/'

    #filename = 'conc_point_we2dop.csv'
    #folder = 'electrode_ratio/we2_doubled/'

    filepath = directory + folder + filename

    savename = 'gold_concentrations_point_plot_1mm_final'

    result = read_file_csv(filepath, 5)

    #plt.rcParams.update({'font.size': 16})

    #fig1 = plt.figure(figsize=(7.5,5))
    fig1 = plt.figure()
    plot_solid, = plt.plot(result[:, 0], result[:, 1], label='solid gold (0/0.075)')
    plot_dis, = plt.plot(result[:, 0], result[:, 2], label='dissolved gold (0/0.075)')
    plot_solid_2, = plt.plot(result[:, 0], result[:, 3], label='solid gold (0/0.75)')
    plot_dis_2, = plt.plot(result[:, 0], result[:, 4], label='dissolved gold (0/0.75)')
    plt.xlabel('time [s]')
    plt.ylabel('concentration [mol/m]')
    plt.legend(handles=[plot_solid, plot_dis, plot_solid_2, plot_dis_2])
    #plt.legend(handles=[plot_solid_2])
    plt.show()
    fig1.savefig(directory + folder + savename + '.png', dpi=600, format='png')

def plot_conc_multiple():
    """
    plots the concentration of the dissolved/solid gold over time (at the probed point)
    :return: nothing
    """

    filename = 'conc_point_20mM.csv'
    folder = 'images_surface/concentrations_at_point/'
    filepath = directory + folder + filename
    result1 = read_file_csv(filepath, 5)

    filename = 'conc_point_0-5mm_3.csv'
    folder = 'membrane_thickness/0.5mm/'
    filepath = directory + folder + filename
    result2 = read_file_csv(filepath, 5)

    filename = 'conc_point_1mm.csv'
    folder = 'membrane_thickness/1mm/'
    filepath = directory + folder + filename
    result3 = read_file_csv(filepath, 5)

    savename = 'gold_concentrations_point_plot_multiple'

    plt.rcParams.update({'font.size': 16})

    fig1 = plt.figure(figsize=(7.5,5))
    plot1, = plt.plot(result1[:, 0], result1[:, 1], label='0.1 mm')
    plot2, = plt.plot(result2[:, 0], result2[:, 3], label='0.5 mm')
    plot3, = plt.plot(result3[:, 0], result3[:, 3], label='1 mm')
    plt.xlabel('time [s]')
    plt.ylabel('concentration [mol/m]')
    plt.legend(handles=[plot1, plot2, plot3])
    plt.show()
    fig1.savefig(directory + folder + savename + '.png', dpi=600, format='png')


def calculate_gold_slope():
    """
    plot the gold concentrations and calculate the slope at the beginning of the curve where it is linear
    :return: the slope of the curve
    """

    filename = 'conc_point_5mM.csv'
    folder = 'images_surface/concentrations_at_point/'

    filepath = directory + folder + filename

    savename = 'gold_concentrations_point_plot_5mM'

    result = read_file_csv(filepath, 5)

    fig1 = plt.figure()
    plt.plot(result[:,0], result[:,1])
    plt.xlabel('time [s]')
    plt.ylabel('gold concentration [M]')
    plt.show()
    #fig1.savefig(directory + folder + savename + '.png', dpi=600, format='png')
    #plt.close()



    print(len(result))
    ind1 = 85
    ind2 = 98
    #print(result[82][1])
    #print(result[100][1])
    print(result[ind1:ind2,1])
    slope, intercept = np.polyfit(result[ind1:ind2,0], result[ind1:ind2,1], 1)
    print(slope)
    return slope


def integrate_flux():
    """
    integrates the gold flux over the whole time period it was measured to get the amount of plated gold
    :return: the total amount of plated gold
    """

    filename = 'gold_flux_s2.csv'
    savename = 'gold_flux_plot_2'
    #filename = 'total_flux_s1.csv'
    #savename = 'total_flux_plot'

    filepath = directory + filename
    result = read_file_csv(filepath, 5)

    fig1 = plt.figure()
    plt.plot(result[:, 0], result[:, 1])
    plt.xlabel('time [s]')
    plt.ylabel('gold flux [mol/(m*s)]')
    fig1.savefig(directory + savename + '.png', dpi=600, format='png')
    plt.show()
    # plt.close()

    # 50 => 0.5 s
    # 1250 => 12.5 s

    total_gold = np.trapz(result[50:1000, 1], x= result[50:1000, 0])
    print(total_gold)
    return total_gold

def lost_gold():
    """
    calculates how much gold has been plated, i.e. the difference between the amount of solid gold at the beginning
    and the amount of dissolved gold which has not been plated at the latest measured time point
    :return: the amount of plated gold [mol/m]
    """

    filename_dis = 'cAuaq_int_s1.csv'
    filename_solid = 'cAu_int_s1.csv'
    filepath_dis = directory + filename_dis
    filepath_solid = directory + filename_solid

    filepath = directory + filename_dis
    result_dis = read_file_csv(filepath, 5)
    filepath = directory + filename_solid
    result_solid = read_file_csv(filepath, 5)

    plated = result_solid[0,1] - result_dis[-1,1]
    print('solid gold at beginning: ' + str(result_solid[0,1]))
    print('dissolved gold in the end: ' + str(result_dis[-1,1]))
    print('total plated gold: ' + str(plated))
    return plated


def plot_slopes():
    savename = 'plot_slope'
    folder = 'images_surface/concentrations_at_point/'

    concentrations = [5, 10, 20, 50, 100]
    slopes = [0.006583343861340998, 0.01888162326287499, 0.05198769000647241, 0.14638923681988505, 0.3400166795254837]
    #slopes = [0.00652305932753329, 0.016669715596946487, 0.04753105078673514, 0.14009713701790644, 0.30856726808927937]

    fig1 = plt.figure()
    plt.plot(concentrations, slopes)
    plt.xlabel('iodide concentration [mM]')
    plt.ylabel('slope')
    plt.show()
    fig1.savefig(directory + folder + savename + '.png', dpi=600, format='png')
    # plt.close()

def plot_remaining_gold():
    savename = 'plot_remaining_gold'
    folder = 'images_surface/'

    concentrations = [10, 20, 50, 100]
    remaining_gold = [8.4762E-11, 7.9210E-11, 7.7695E-11, 7.8688E-11]
    solid_gold_at_beginning = 8.8797E-9

    remaining_percentage = [100 / solid_gold_at_beginning * remaining_gold[0],
                         100 / solid_gold_at_beginning * remaining_gold[1],
                         100 / solid_gold_at_beginning * remaining_gold[2],
                         100 / solid_gold_at_beginning * remaining_gold[3]]
    print(remaining_percentage)

    plated_percentage = [100 - 100 / solid_gold_at_beginning * remaining_gold[0],
                         100 - 100 / solid_gold_at_beginning * remaining_gold[1],
                         100 - 100 / solid_gold_at_beginning * remaining_gold[2],
                         100 - 100 / solid_gold_at_beginning * remaining_gold[3]]
    print(plated_percentage)

    #value at 5 mM: 3.6948E-10 --> not representative because the gold has not yet been completely plated

    """
    fig1 = plt.figure()
    plt.plot(concentrations, remaining_gold)
    plt.xlabel('iodide concentration [mM]')
    plt.ylabel('remaining dissolved gold [mol/m]')
    plt.show()
    #fig1.savefig(directory + folder + savename + '.png', dpi=600, format='png')
    plt.close()
    """

    fig2 = plt.figure()
    plt.plot(concentrations, plated_percentage)
    plt.xlabel('iodide concentration [mM]')
    plt.ylabel('amount of plated gold [%]')
    plt.show()
    #fig2.savefig(directory + folder + savename + '.png', dpi=600, format='png')
    #plt.close()



if __name__ == '__main__':
    plot_gold_concentration()
    #calculate_gold_slope()
    #integrate_flux()
    #lost_gold()
    #plot_slopes()
    #plot_remaining_gold()
    #plot_conc_multiple()