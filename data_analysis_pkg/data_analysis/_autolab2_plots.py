from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from .objectives import f1,f2,f3,f12,f23,f123
from matplotlib.lines import Line2D

def plot_all_measurements(self,x = 'measurement_up_potential', y ='measurement_up_current',
                          x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                          pot_region = '', save_name = ''):
    """ plots all the cv curves adn saves in the respective directory"""


    for i in range(self.dataFrame.shape[0]):
        fig = plt.figure()

        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]


        if pot_region != '':
            curve_points1 = potential>pot_region[0]
            curve_points2 = potential<pot_region[1]
            curve_points = np.all([curve_points1, curve_points2], axis = 0)

        else:
            curve_points = potential==potential


        plt.plot(potential[curve_points], current[curve_points])
        plt.xlabel(x_axis_label)
        plt.ylabel(y_axis_label)
        #print(self.dataFrame['directory'].values[i] + '_' + self.dataFrame['label'].values[i] + '.png')
        plt.title(save_name + '_' + self.dataFrame['label'].values[i])
        fig.savefig(self.dataFrame['directory'].values[i] + save_name + '_' + self.dataFrame['label'].values[i] + '.png', format = 'png', dpi = 300)
        # plt.show()
        plt.close()


def plot_all_measurements_impedance(self,x = 'impdance_frequency', y='impedance_magnitude',
                         x_axis_label = 'frequency [Hz]', y_axis_label = 'impedance [$\Omega$]',
                         pot_region = '', save_name = '', save_dir = ''):
    """ plots all the impedance curves
    variables current and potentail are not really current and potential and are ther because of lazyness
    of someone who wrote the code

    """


    for i in range(self.dataFrame.shape[0]):
        fig = plt.figure()

        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]


        if pot_region != '':
            curve_points1 = potential>pot_region[0]
            curve_points2 = potential<pot_region[1]
            curve_points = np.all([curve_points1, curve_points2], axis = 0)

        else:
            curve_points = potential==potential


        plt.loglog(potential[curve_points], current[curve_points])
        plt.xlabel(x_axis_label)
        plt.ylabel(y_axis_label)
        print(self.dataFrame['directory'].values[i] + '_' + self.dataFrame['label'].values[i] + '.png')
        if save_dir == '':
            save_dir = self.dataFrame['directory'].values[i]
            
        fig.savefig(save_dir + save_name + '_' + self.dataFrame['label'].values[i] + '.png', format = 'png', dpi = 300)
        plt.close()





def plot_multiple_measurements_normalized_to_plating(self, x = 'measurement_up_potential', y ='measurement_up_current',
                                                      x_axis_label = 'potential [V]', y_axis_label = 'normalized current',
                                                      pot_region = '', save_name = '', index_list = '', color_list = '', label_list = '', legend = True):
    """plots multiple curves into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])




    for i in index_list:

        if label_list == '':
            label = self.dataFrame['label'].values[i]
        else:
            label = label_list[i]


        current = self.dataFrame[y].values[i]
        current = (current/current[0])
        potential = self.dataFrame[x].values[i]
        #print(current)

        if pot_region != '':
            curve_points1 = potential>pot_region[0]
            curve_points2 = potential<pot_region[1]
            curve_points = np.all([curve_points1, curve_points2], axis = 0)

        else:
            curve_points = potential==potential






        if color_list == '':
            plt.plot(potential[curve_points], current[curve_points], label = label)
        else:
            plt.plot(potential[curve_points], current[curve_points], label = label, color = color_list[i])


    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    if legend == True:
        plt.legend()

    fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
    plt.close()

def plot_multiple_measurements_normalized_to_pos(self, x = 'measurement_up_potential', y ='measurement_up_current',
                                                      x_axis_label = 'potential [V]', y_axis_label = 'normalized current',
                                                      pot_region = '', save_name = '', index_list = '', color_list = '', label_list = '', legend = True):
    """plots multiple curves into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])




    for i in index_list:

        if label_list == '':
            label = self.dataFrame['label'].values[i]
        else:
            label = label_list[i]


        current = self.dataFrame[y].values[i]
        current = (current/current[len(current)-1])
        potential = self.dataFrame[x].values[i]
        #print(current)

        if pot_region != '':
            curve_points1 = potential>pot_region[0]
            curve_points2 = potential<pot_region[1]
            curve_points = np.all([curve_points1, curve_points2], axis = 0)

        else:
            curve_points = potential==potential






        if color_list == '':
            plt.plot(potential[curve_points], current[curve_points], label = label)
        else:
            plt.plot(potential[curve_points], current[curve_points], label = label, color = color_list[i])


    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    if legend == True:
        plt.legend()

    fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
    plt.close()





def plot_multiple_measurements(self, x = 'measurement_up_potential', y ='measurement_up_current',
                               x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                               pot_region = '', save_name = '', index_list = '', label_list = '', color_list = '', save_dir = '', marker_list = '', group_by_condition = False,
                               color_by_concentration = False, adapt_unit_x = 1, adapt_unit_y = 1, legend = True, transparent = False):
    """plots multiple curves into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])


    c_max = 0
    c_true = 0
    markers = list(Line2D.markers.keys())
    label_memory = []
    index_color = 0
    #define colors according to color list or label list (or even concentration but the concentration part is rather old)
    if group_by_condition == False:
        for i in index_list:
            if label_list == '':
                label = self.dataFrame['label'].values[i]
            else:
                if label_list[i] in label_memory:
                    label = ''
                else:
                    label = label_list[i]
                    index_color = index_color + 1

                label_memory.append(label)



            try:
                current = self.dataFrame[y].values[i]
                potential = self.dataFrame[x].values[i]


                if pot_region != '':
                    curve_points1 = potential>pot_region[0]
                    curve_points2 = potential<pot_region[1]
                    curve_points = np.all([curve_points1, curve_points2], axis = 0)

                else:
                    curve_points = potential==potential

                current = [x * adapt_unit_y for x in current]
                current = np.array(current)
                potential = [x * adapt_unit_x for x in potential]
                potential = np.array(potential)


                if color_by_concentration:
                    color_list = mpl.rcParams['axes.prop_cycle'].by_key()['color']
                    color_index = self.dataFrame[(self.dataFrame.concentration == self.dataFrame.iloc[i].concentration)].index.min()
                    if color_index > c_max:
                        if color_index == c_true:
                            color_index = c_max
                        else:
                            c_true = color_index
                            color_index = c_max + 1
                            c_max = c_max + 1

                    on_point = [int(len(potential[curve_points])/4),int(2*len(potential[curve_points])/3),int(3*len(potential[curve_points])/4)]
                    plt.plot(potential[curve_points], current[curve_points], label = label, color = color_list[color_index],marker= markers.pop(0) ,markevery=on_point)
                elif color_list == '':
                    plt.plot(potential[curve_points], current[curve_points], label = label, color = 'C'+str(index_color))
                elif color_list == 'black and white':
                    #plt.plot(potential[curve_points], current[curve_points], label = label,color = 'k', marker = marker_list[i], markersize = 0.3)
                    plt.plot(potential[curve_points], current[curve_points], label = label, color = 'k', marker=" ",linestyle = marker_list[i], linewidth = 1)
                else:
                    plt.plot(potential[curve_points], current[curve_points], label = label, color = color_list[i])

            except:
                print(f'Could not plot {self.dataFrame.iloc[i].label}')



    else:
        if self.dataFrame.legend_label[0] == '':
            label_buffer = 'condition'
        else:
            label_buffer = 'legend_label'

        for i in index_list:
            if self.dataFrame[label_buffer].values[i] in label_memory:
                label = ''
            else:
                label = self.dataFrame[label_buffer].values[i]
                index_color = index_color + 1

                label_memory.append(label)



            current = self.dataFrame[y].values[i]
            potential = self.dataFrame[x].values[i]


            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential

            current = [x * adapt_unit_y for x in current]
            current = np.array(current)
            potential = [x * adapt_unit_x for x in potential]
            potential = np.array(potential)


            if color_by_concentration:
                color_list = mpl.rcParams['axes.prop_cycle'].by_key()['color']
                color_index = self.dataFrame[(self.dataFrame.concentration == self.dataFrame.iloc[i].concentration)].index.min()
                if color_index > c_max:
                    if color_index == c_true:
                        color_index = c_max
                    else:
                        c_true = color_index
                        color_index = c_max + 1
                        c_max = c_max + 1

                on_point = [int(len(potential[curve_points])/4),int(2*len(potential[curve_points])/3),int(3*len(potential[curve_points])/4)]
                plt.plot(potential[curve_points], current[curve_points], label = label, color = color_list[color_index],marker= markers.pop(0) ,markevery=on_point)
            elif color_list == '':
                plt.plot(potential[curve_points], current[curve_points], label = label, color = 'C'+str(index_color))
            elif color_list == 'black and white':
                #plt.plot(potential[curve_points], current[curve_points], label = label,color = 'k', marker = marker_list[i], markersize = 0.3)
                plt.plot(potential[curve_points], current[curve_points], label = label, color = 'k', marker=" ",linestyle = marker_list[i], linewidth = 1)
            else:
                plt.plot(potential[curve_points], current[curve_points], label = label, color = color_list[i])





    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    if legend == True:
        plt.legend(fontsize = 'xx-small')
    # fig.show()
    # plt.show()
    
    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]
    fig.savefig(save_dir + save_name + '.png', format = 'png', dpi = 1200, transparent=transparent)
    plt.close()


def plot_multiple_measurements_normalized(self, x = 'measurement_up_potential', y ='measurement_up_current',
                               x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                               pot_region = '', save_name = '', index_list = ''):
    """plots multiple curves into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])

    for i in index_list:


        current = self.dataFrame[y].values[i] # run1: / self.dataFrame['max current'].values[i]
        potential = self.dataFrame[x].values[i]
        print(current)

        if pot_region != '':
            curve_points1 = potential>pot_region[0]
            curve_points2 = potential<pot_region[1]
            curve_points = np.all([curve_points1, curve_points2], axis = 0)

        else:
            curve_points = potential==potential


        plt.plot(potential[curve_points], current[curve_points], label = self.dataFrame['label'].values[i])

    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    plt.legend()

    plt.close()


def plot_multiple_measurements_impedance(self, x ='impdance_frequency', y='impedance_magnitude',
                               x_axis_label = 'frequency [Hz]', y_axis_label = 'impedance [$\Omega$]',
                               pot_region = '', save_name = '', index_list = '', save_dir = '', color_list=''):
    """plots multiple curves into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])

    for i in index_list:


        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]

        if pot_region != '':
            curve_points1 = potential>=pot_region[0]
            curve_points2 = potential<=pot_region[1]
            curve_points = np.all([curve_points1, curve_points2], axis = 0)

        else:
            curve_points = potential==potential

        if color_list == '':
            plt.loglog(potential[curve_points], current[curve_points], label=self.dataFrame['label'].values[i])
        else:
            plt.loglog(potential[curve_points], current[curve_points], label=self.dataFrame['label'].values[i],
                       color=color_list[i])

    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    plt.legend()

    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]
    fig.savefig(save_dir + '_' + save_name + '.png', format = 'png', dpi = 600)
    plt.close()


def plot_measurement_comparison(self, x = 'target_quantity', y ='max current',
                                         x_axis_label='', y_axis_label='',
                                         pot_region='', save_name='', index_list=''):
    """plots multiple curves into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])

    x_data = np.zeros(len(index_list))
    y_data = np.zeros(len(index_list))

    for i in index_list:
        x_data[i] = self.dataFrame[x].values[i]
        y_data[i] = self.dataFrame[y].values[i]

    plt.plot(x_data, y_data*1e6,'o', label=self.dataFrame['label'].values[i])

    plt.grid()
    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    # plt.legend()

    fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format='png', dpi=600)
    plt.close()


def plot_fits(self, show_residuals = False, save_dir = None):
    """
    Goes though the dataframe and creates figures for all fits.
    """
    df = self.dataFrame
    for idx, stest in df.iterrows():
        print('Execute plot_fits {}/{}'.format(idx+1, df.shape[0]))
        label = stest.label
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max

        # Save Figure Settings
        if save_dir is None:
            save_dir = stest.directory + 'FitFigures/'
            label = ''
        save_dir += '/' if save_dir[-1] != '/' else ''

        #Range for focused plot.
        pot_range_min_fit = max(-0.2, vcmax - 1.5*(vcmin_pp-vcmax))
        pot_range_max_fit = vcmax + 1.5*(vcmin_pp-vcmax)
        x_focused = potential[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]
        y_focused = current[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]

        #Full range.
        pot_range_min = -0.2
        pot_range_max = 0.8
        x_full = potential[(potential>pot_range_min) & (potential < pot_range_max)]
        y_full = current[(potential>pot_range_min) & (potential < pot_range_max)]




        # Go through fits for that measurement.
        for fit_parameters in filter(lambda col: 'params' in col, df.columns):
            try:
                
                fit_params = stest[fit_parameters]
                try:
                    algorithm_label = fit_params['algorithm']
                except:
                    fig, axs = plt.subplots(1)
                    fig.suptitle(label)
                    axs.plot(x_full, y_full,'-', label = 'data')
                    axs.grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                    axs.set_xlabel('potential [V]')
                    axs.set_ylabel('current [A]')
                    Path(save_dir + algorithm_label + '/' ).mkdir(parents=True, exist_ok=True)
                    fig.savefig(save_dir + algorithm_label + '/'  + label + '.png', dpi=600, format='png')
                    print('--> Stored as: ' + label  + '.png')
                    continue
                
                
                params_values = list(fit_params.values())[1:]
                

                fig, axs = plt.subplots(2)
                fig.suptitle(label + algorithm_label)
                axs[0].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                axs[0].set_xlabel('potential [V]')
                axs[0].set_ylabel('current [A]')

                axs[0].axvline(vcmax, color = 'green', linestyle = '--', linewidth=0.3)
                axs[0].axvline(vcmin_pp, color = 'violet', linestyle = '--',linewidth=0.3)
                axs[0].axvline(pot_range_min_fit, color = 'red', linestyle = '--', linewidth = 0.3)
                axs[0].axvline(pot_range_max_fit, color = 'red', linestyle = '--', linewidth = 0.3)


                # calculate the fit line
                y_total_fit = f123(x_full, *params_values)
                y_linear = f1(x_full, *params_values)
                y_gauss = f2(x_full,*params_values)
                y_exp = f3(x_full, *params_values)

                axs[0].plot(x_full, y_full,'-', label = 'data')
                axs[0].plot(x_full, y_total_fit, '--', color='red', label = algorithm_label)
                if True:
                    axs[0].plot(x_full, y_linear, '--', label = 'f1')
                if True:
                    axs[0].plot(x_full, y_gauss, '--', label = 'f2')
                if True:
                    axs[0].plot(x_full, y_exp, '--', label = 'f3')

                if show_residuals:
                    res = (y_total_fit-y_full)
                    axs[1].plot(x_full, res, label = 'residuals f123 - data')
                    axs[1].set_xlabel('potential [V]')
                    axs[1].axhline(0, linestyle = '--',c='gray', linewidth = 0.2)
                    axs[1].set_ylabel('residuals in [A]')
                        # axs[1].set_ylim([max(abs(res)), -max(abs(res))])
                else:
                    #Plot Overview
                    x = x_focused
                    y = y_focused
                    # calculate the fit line
                    y_total_fit = f123(x, *params_values)
                    y_linear = f1(x, *params_values)
                    y_gauss = f2(x, *params_values)
                    y_exp = f3(x, *params_values)

                    axs[1].plot(x, y, '-', label = 'data')
                    axs[1].plot(x, y_total_fit, '--', color='red', label = algorithm_label)
                    if True:
                        axs[1].plot(x, y_linear, '--', label = 'f1')
                    if True:
                        axs[1].plot(x, y_gauss, '--', label = 'f2')
                    if True:
                        axs[1].plot(x, y_exp, '--', label = 'f3')

                    axs[1].grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
                    axs[1].set_xlabel('potential [V]')
                    axs[1].set_ylabel('current [A]')
                    axs[1].legend(fontsize = 'xx-small')
                    axs[1].set_ylim(min(min(y),0), icmax*1.1)

                axs[0].legend(fontsize = 'xx-small')
                # Create Folder if needed
                Path(save_dir + algorithm_label + '/' ).mkdir(parents=True, exist_ok=True)
                fig.savefig(save_dir + algorithm_label + '/'  + label + '_' + algorithm_label + '.png', dpi=600, format='png')
                print('--> Stored as: ' + label + '_' + algorithm_label + '.png')
                #plt.show()
                plt.close()
            except:
                print('Error in plotting {} : {}'.format(stest.label,algorithm_label ))


def plot_multiple_measurements_twoinone(self, x1='OCP_time_first', y1='OCP_potential_first', x2='OCP_time_second', y2='OCP_potential_second',
                               x_axis_label='time [s]', y_axis_label='measured OCP value [V]', data_label_1='first', data_label_2='second',
                               plot_region='', save_name='', index_list='', color_list='', save_dir=''):
    """plots multiple curves from two separate measurements into one plot in the first directory"""

    fig = plt.figure()

    if index_list == '':
        index_list = range(self.dataFrame.shape[0])

    for i in index_list:
        try:

            x1_data = self.dataFrame[x1].values[i]
            y1_data = self.dataFrame[y1].values[i]
            x2_data = self.dataFrame[x2].values[i]
            y2_data = self.dataFrame[y2].values[i]

            if plot_region != '':
                curve_points_larger = x1_data > plot_region[0]
                curve_points_smaller = x1_data < plot_region[1]
                curve_points_1 = np.all([curve_points_larger, curve_points_smaller], axis=0)
                curve_points_larger = x2_data > plot_region[0]
                curve_points_smaller = x2_data < plot_region[1]
                curve_points_2 = np.all([curve_points_larger, curve_points_smaller], axis=0)
            else:
                curve_points_1 = x1_data == x1_data
                curve_points_2 = x2_data == x2_data

            if color_list == '':
                plt.plot(x1_data[curve_points_1], y1_data[curve_points_1], label=self.dataFrame['label'].iloc[i] + ' ' + data_label_1)
                plt.plot(x2_data[curve_points_2], y2_data[curve_points_2], label=self.dataFrame['label'].iloc[i] + ' ' + data_label_2)
            else:
                plt.plot(x1_data[curve_points_1], y1_data[curve_points_1], label=self.dataFrame['label'].iloc[i] + ' ' + data_label_1,
                         color=color_list[0][i])
                plt.plot(x2_data[curve_points_2], y2_data[curve_points_2], label=self.dataFrame['label'].iloc[i] + ' ' + data_label_2,
                         color=color_list[1][i])
        except:
            print(f'Could not plot {self.dataFrame.iloc[i].label}')

    plt.xlabel(x_axis_label)
    plt.ylabel(y_axis_label)
    plt.legend(fontsize='xx-small')
    # fig.show()
    # plt.show()

    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]
    fig.savefig(save_dir + '_' + save_name + '.png', format='png', dpi=300)
    plt.close()

