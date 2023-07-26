from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from .objectives import f1,f2,f3,f12,f23,f123
from matplotlib.lines import Line2D


def plot_measurements(self, x = 'measurement_up_potential', y ='measurement_up_current',
                               x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                               pot_region = '', save_name = '', index_list = '', label_list = '', color_list = '', save_dir = '', marker_list = '', group_by_condition = False,
                               color_by_concentration = False, adapt_unit_x = 1, adapt_unit_y = 1, legend = True, transparent = False):
    return ''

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



            # try:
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

            # except:
            #     print(f'Could not plot {self.dataFrame.iloc[i].label}')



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

