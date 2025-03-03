from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from .objectives import f1,f2,f3,f12,f23,f123
from matplotlib.lines import Line2D
import plotly.graph_objs as go
import plotly.io as pio
from auxilliaries.plotly_plotting_library import plotting_style, get_color_list
import os
import warnings


def plot_bars(self, y, y_label='', save_name='', save_dir = ''):


    """
    Plot a grouped bar chart with error bars and coefficient of variation (CV) labels.

    :param y: str
        The column name of the values to be plotted on the y-axis.

    :param save_name: str, optional
        The filename to save the plot. Defaults to an empty string (no save).

    :param save_dir: str, optional
        The directory to save the plots. Defaults to an empty string medaning it gets saved in self.dataFrame['directory'].values[0]


    :type self: YourClass
        A reference to the instance of the class.

    :return: None
        (displays the plot and optionally saves it to a file).

    :note:
        - The function assumes that 'self.dataFrame' is a pandas DataFrame containing the data.
        - The DataFrame should have columns corresponding to 'y', 'y_err', 'condition', 'concentration', and 'directory'.
    """


    # Sorts by condition and then groups Group the data by legend_label
    grouped = self.dataFrame.sort_values('condition').groupby(['legend_label', 'condition']).agg(
        signal_mean=(y, 'mean'),
        signal_std=(y+'_std', 'mean'),
        signal_cv=(y+'_cv', 'mean')
    ).reset_index()
    # Sort the data by legend_label for a consistent plot
    grouped = grouped.sort_values('legend_label')

    conditions = self.dataFrame['condition'].unique()


    # Create the bar plot the for loop is for the colors
    fig, ax = plt.subplots()
    for  condition in conditions:
        condition_group = grouped[grouped['condition'] == condition]
        bars = ax.bar(condition_group['legend_label'], condition_group['signal_mean'],
           yerr=condition_group['signal_std'], capsize=5,  label=condition)

        # Add CV labels to the bars
        labels = ['CV\n{:.1%}'.format(cv) for cv in condition_group['signal_cv']]
        ax.bar_label(bars, labels=labels, label_type='center', color='white')


    # Rotate the x-axis labels for better visibility
    plt.xticks(rotation=90)

    #add ylabelfi
    plt.ylabel(y_label)




    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]

    fig.savefig(os.path.join(save_dir, save_name) + '_comparison_plot.png', format='png',
                    dpi=300)


def plot_dose(self, y_name, y_axis_label='', save_name='', analyte_concentration_unit='', save_dir = '', colorscheme = 'individual', png = False):

    """
    Plot dose-response data points and corresponding error bars.

    :param y_name: str
        The name of the column containing the y-axis data for the dose-response curve.

    :param y_axis_label: str, optional
        Label for the y-axis. Defaults to an empty string.

    :param save_name: str, optional
        The base filename to save the plots. Defaults to an empty string

    :param save_dir: str, optional
        The directory to save the plots. Defaults to an empty string medaning it gets saved in self.dataFrame['directory'].values[0]

    :param analyte_concentration_unit: str, optional
        The unit of concentration for the analyte. Defaults to an empty string.

    :type self: YourClass
        A reference to the instance of the class.

    :return: None
        (displays the dose-response plot and the corresponding error bar plot).

    :note:
        - The function assumes that 'self.dataFrame' is a pandas DataFrame containing the data.
        - The DataFrame should have columns named 'condition', 'concentration', 'y_name', 'y_name_mean', and 'y_name_std'.
        - The function uses Plotly to plot the dose-response data points and the corresponding error bars.
        - The plots are saved as HTML files with filenames based on 'save_name' and 'analyte_concentration_unit'.
    """




    fig = go.Figure()
    fig_errorbar = go.Figure()


    for cond in self.dataFrame['condition'].unique():
        indices = self.dataFrame.loc[self.dataFrame.condition == cond].index

        if png:
            figpng, ax = plt.subplots()
            plt.errorbar(self.dataFrame.loc[self.dataFrame.condition == cond,'concentration'],self.dataFrame.loc[self.dataFrame.condition == cond, y_name+'_mean'],
                         yerr=self.dataFrame.loc[self.dataFrame.condition == cond, y_name+'_std'],
                         linestyle = 'None', markersize = 8, elinewidth=1, capthick=1, capsize=6)
            plt.xlabel('concentration [' + analyte_concentration_unit + ']')
            plt.ylabel(y_axis_label)
            plt.axhline(2.47e-8,linestyle = '--',  linewidth = 1, color = 'grey', marker = 'None')
            figpng.savefig(os.path.join(save_dir, save_name)  + '_dose_errorbar.png',transparent=True, format = 'png', dpi = 300)
            plt.close()

        fig.add_trace(
            go.Scattergl(
                x=[self.dataFrame['concentration'][i] for i in indices],
                y=[self.dataFrame[y_name][i] for i in indices],
                mode='markers',
                name=cond
                , showlegend=True
            )
        )

        fig_errorbar.add_trace(
            go.Scattergl(
                x=self.dataFrame.loc[self.dataFrame.condition == cond,'concentration'],
                y=self.dataFrame.loc[self.dataFrame.condition == cond, y_name+'_mean'],
                mode='markers',
                name=cond,
                showlegend=True,
                error_y=dict(
                    type='data',  # This specifies that the error bars are data-based
                    array=self.dataFrame.loc[self.dataFrame.condition == cond, y_name+'_std'],
                    visible=True,)

            )
        )


    fig.update_layout(
        xaxis=dict(title='concentration [' + analyte_concentration_unit + ']'),
        yaxis=dict(title=y_axis_label)
    )


    fig_errorbar.update_layout(
        xaxis=dict(title='concentration [' + analyte_concentration_unit + ']'),
        yaxis=dict(title=y_axis_label)
    )

    plotting_style(fig, colorscheme)
    plotting_style(fig_errorbar)

    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]

    pio.write_html(fig, os.path.join(save_dir, save_name)  + '_dose_datapoints.html', auto_open=False)
    pio.write_html(fig_errorbar, os.path.join(save_dir, save_name)  + '_dose_errorbar.html', auto_open=False)





def plot_measurements(self, x_name = 'measurement_up_potential', y_name ='measurement_up_current',
                                x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                               x_range = [-0.5,0.3],
                               save_name = '', colorscheme = 'individual', save_dir = '',
                               adapt_unit_x = 1, adapt_unit_y = 1):
    """
    Plots multiple curves into an interacive zoomable plotly graph.
    It is saved in the first directory.


    :param x_name: str, optional
        The column name for the x-axis data. Defaults to 'measurement_up_potential'.

    :param y_name: str, optional
        The column name for the y-axis data. Defaults to 'measurement_up_current'.

    :param x_axis_label: str, optional
        Label for the x-axis. Defaults to 'potential [V]'.

    :param y_axis_label: str, optional
        Label for the y-axis. Defaults to 'current [A]'.

    :param x_range: list, optional
        The range of values to be displayed on the x-axis. Defaults to [-0.5, 0.3].

    :param save_name: str, optional
        The filename to save the plot. Defaults to an empty string.

    :param colorscheme: str, optional
        The color scheme for the plot. Defaults to 'individual'.

    :param save_dir: str, optional
        The directory where the plot will be saved. Defaults to an empty string medaning it gets saved in self.dataFrame['directory'].values[0]

    :param adapt_unit_x: float, optional
        The scaling factor for the x-axis data. Defaults to 1.

    :param adapt_unit_y: float, optional
        The scaling factor for the y-axis data. Defaults to 1.

    :type self: YourClass
        A reference to the instance of the class.

    :return: None
        (displays the plot and optionally saves it to a file).

    :note:
        - The function assumes that 'self.dataFrame' is a pandas DataFrame containing the data.
        - The DataFrame should have columns corresponding to 'x_name', 'y_name', 'label_buffer', 'directory', etc.
        - The 'label_buffer' column is used for labels in the plot legend.
        - The function uses Plotly for plotting and provides various options for customizing the plot.
    """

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

    color_list = get_color_list(color=colorscheme)
    label_color_dict = {}
    legend_added_labels = set()
    ymin= 0
    ymax = 0


    for i in index_list:
        ymin= 0
        ymax = 0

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

        if np.max(y[(x > x_range[0]) & (x < x_range[1])]) > ymax:
            ymax = np.max(y[(x > x_range[0]) & (x < x_range[1])])
        if np.min(y[(x > x_range[0]) & (x < x_range[1])]) < ymax:
            ymin = np.min(y[(x > x_range[0]) & (x < x_range[1])])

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

    fig.update_xaxes(range=x_range)
    fig.update_yaxes(range=[ymin, ymax])
    pio.write_html(fig, file=os.path.join(save_dir, save_name) +'.html', auto_open=False)




def plot_multiple_measurements(self, x = 'measurement_up_potential', y ='measurement_up_current',
                               x_axis_label = 'potential [V]', y_axis_label = 'current [A]',unit_x_offset = 0,
                               pot_region = '', save_name = '', index_list = '', label_list = '', color_list = '', save_dir = '', marker_list = '', group_by_condition = False,
                               color_by_concentration = False, adapt_unit_x = 1, adapt_unit_y = 1, legend = True, transparent = False):

    """
       Plot multiple measurements into one not interactable matplotlib plot with customizable options.

       :param x: str, optional
           The name of the column containing the x-axis data. Defaults to 'measurement_up_potential'.

       :param y: str, optional
           The name of the column containing the y-axis data. Defaults to 'measurement_up_current'.

       :param x_axis_label: str, optional
           Label for the x-axis. Defaults to 'potential [V]'.

       :param y_axis_label: str, optional
           Label for the y-axis. Defaults to 'current [A]'.

       :param pot_region: str, optional
           A string representing the range of potential values to be plotted. Defaults to an empty string.

       :param save_name: str, optional
           The base filename to save the plot. Defaults to an empty string (no save).

       :param index_list: list or str, optional
           The list of indices or the name of a column in the DataFrame for selecting specific data points. Defaults to an empty string.

       :param label_list: list or str, optional
           The list of labels or the name of a column in the DataFrame for customizing data point labels. Defaults to an empty string.

       :param color_list: list or str, optional
           The list of colors or the name of a column in the DataFrame for customizing data point colors. Defaults to an empty string.

       :param save_dir: str, optional
           The directory where the plot will be saved. Defaults to an empty string medaning it gets saved in self.dataFrame['directory'].values[0]


       :param marker_list: list or str, optional
           The list of markers or the name of a column in the DataFrame for customizing data point markers. Defaults to an empty string.

       :param group_by_condition: bool, optional
           If True, group the data points based on the 'condition' column. Defaults to False.

       :param color_by_concentration: bool, optional
           If True, color the data points based on the 'concentration' column. Defaults to False.

       :param adapt_unit_x: float, optional
           The scaling factor for the x-axis data. Defaults to 1.

       :param adapt_unit_y: float, optional
           The scaling factor for the y-axis data. Defaults to 1.

       :param legend: bool, optional
           If True, display the legend. Defaults to True.

       :param transparent: bool, optional
           If True, set the background of the plot to be transparent. Defaults to False.

       :type self: YourClass
           A reference to the instance of the class.

       :return: None
           (saves the plot as a PNG file based on 'save_name' and 'save_dir').

       :note:
           - The function assumes that 'self.dataFrame' is a pandas DataFrame containing the data.
           - The DataFrame should have columns corresponding to 'x', 'y', 'label', 'condition', 'concentration', etc.
           - The function uses Matplotlib for plotting and provides various options for customizing the plot.
       """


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
            potential = [x * adapt_unit_x + unit_x_offset for x in potential]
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
    fig.savefig(os.path.join(save_dir, save_name) + '.png', format = 'png', dpi = 300, transparent=transparent)
    plt.close()




def plot_all_measurements(self,x = 'measurement_up_potential', y ='measurement_up_current',
                          x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                          pot_region = '', save_name = ''):
    """
    Plot all the CV curves and save them in the respective directory.

    :param x: str, optional
        The name of the column containing the x-axis data. Defaults to 'measurement_up_potential'.

    :param y: str, optional
        The name of the column containing the y-axis data. Defaults to 'measurement_up_current'.

    :param x_axis_label: str, optional
        Label for the x-axis. Defaults to 'potential [V]'.

    :param y_axis_label: str, optional
        Label for the y-axis. Defaults to 'current [A]'.

    :param pot_region: str, optional
        A string representing the range of potential values to be plotted. Defaults to an empty string.

    :param save_name: str, optional
        The base filename to save the plots. Defaults to an empty string (no save).

    :type self: YourClass
        A reference to the instance of the class.

    :return: None
        (saves multiple plots, one for each CV curve, in their respective directories).

    :note:
        - The function assumes that 'self.dataFrame' is a pandas DataFrame containing the data.
        - The DataFrame should have columns corresponding to 'x', 'y', 'label', and 'directory'.
        - The function uses Matplotlib for plotting and saves multiple plots, one for each CV curve, in their respective directories.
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


        plt.plot(potential[curve_points], current[curve_points])
        plt.xlabel(x_axis_label)
        plt.ylabel(y_axis_label)
        #print(self.dataFrame['directory'].values[i] + '_' + self.dataFrame['label'].values[i] + '.png')
        plt.title(save_name + '_' + self.dataFrame['label'].values[i])
        fig.savefig(self.dataFrame['directory'].values[i] + save_name + '_' + self.dataFrame['label'].values[i] + '.png', format = 'png', dpi = 300)
        # plt.show()
        plt.close()
