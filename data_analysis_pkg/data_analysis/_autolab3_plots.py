from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from .objectives import f1,f2,f3,f12,f23,f123
from matplotlib.lines import Line2D
import plotly.graph_objs as go
import plotly.io as pio
from auxilliaries.plotly_plotting_library import plotting_style, get_color_list


# def plot_dose_datapoints(self,y_name, y_axis_label='', save_name='', analyte_concentration_unit=''):
#     fig, ax = plt.subplots()
#     ax.set_xlabel('concentration [' + analyte_concentration_unit + ']')
#     ax.set_ylabel(y_axis_label)
#
#     for count, cond in enumerate(self.dataFrame['condition']):
#         indices = self.dataFrame.loc[self.dataFrame.condition == cond].index
#         ax.scatter([self.dataFrame['concentration'][i] for i in indices], [np.array(self.dataFrame[[y_name]])[i] for i in indices], label=cond)
#
#     fig.savefig(self.dataFrame['directory'].values[0] + save_name  + '_dose_datapoints.png', format = 'png', dpi =300)



def plot_dose_datapoints(self, y_name, y_axis_label='', save_name='', analyte_concentration_unit=''):
    fig = go.Figure()

    for cond in self.dataFrame['condition'].unique():
        indices = self.dataFrame.loc[self.dataFrame.condition == cond].index

        print(cond)
        fig.add_trace(
            go.Scattergl(
                x=[self.dataFrame['concentration'][i] for i in indices],
                y=[self.dataFrame[y_name][i] for i in indices],
                mode='markers',
                name=cond
                , showlegend=True
            )
        )

    fig.update_layout(
        xaxis=dict(title='concentration [' + analyte_concentration_unit + ']'),
        yaxis=dict(title=y_axis_label)
    )

    plotting_style(fig)

    pio.write_html(fig, file=self.dataFrame['directory'].values[0] + save_name  + '_dose_datapoints.html', auto_open=True)




def plot_measurements(self, x_name = 'measurement_up_potential', y_name ='measurement_up_current',
                               x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                               save_name = '', color = 'individual', save_dir = '',
                               adapt_unit_x = 1, adapt_unit_y = 1, legend = True, transparent = False):
    """plots multiple curves into one plot in the first directory"""

    fig = go.Figure()


    index_list = range(self.dataFrame.shape[0])

    c_max = 0
    c_true = 0
    label_memory = []
    index_color = 0

    if self.dataFrame.legend_label[0] == '':
        label_buffer = 'condition'
    else:
        label_buffer = 'legend_label'

    color_list = get_color_list(color=color)
    label_color_dict = {}
    legend_added_labels = set()

    for i in index_list:
        label = self.dataFrame[label_buffer].values[i]

        # if the label has not been encountered before, assign a color to it
        if label not in label_color_dict:
            label_color_dict[label] = color_list[index_color]
            index_color = (index_color + 1) % len(color_list)  # avoid going beyond the color list


        y = self.dataFrame[y_name].values[i]
        x = self.dataFrame[x_name].values[i]

        #adatpt data to fit axis
        y = [datapoint * adapt_unit_y for datapoint in y]
        y = np.array(y)
        x = [datapoint* adapt_unit_x for datapoint in x]
        x = np.array(x)

        # Add the trace with the specified color and label
        # make legend appear only for the first occurrence of the label
        if label not in legend_added_labels:
            show_legend = True
            legend_added_labels.add(label)
        else:
            show_legend = False

        fig.add_trace(go.Scattergl(x=x, y=y, mode='markers', name=label, legendgroup=label,
                                   marker=dict(color=label_color_dict[label]), showlegend=show_legend))



    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]

    plotting_style(fig)
    # Add x and y labels
    fig.update_layout(
    xaxis_title=x_axis_label,
    yaxis_title=y_axis_label,
        yaxis = dict(  tickformat = '.1e'))
    pio.write_html(fig, file=save_dir + save_name +'.html', auto_open=True)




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
    fig.savefig(save_dir + save_name + '.png', format = 'png', dpi = 300, transparent=transparent)
    plt.close()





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
