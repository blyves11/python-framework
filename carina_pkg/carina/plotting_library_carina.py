import matplotlib as mpl
import matplotlib.pyplot as plt


def standard_figure_settings_carina(figsize_x = 8.5, figsize_y = 8.5):
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    #print(mpl.rcParams.keys())


    mpl.rcParams['legend.frameon'] = False
    #mpl.rcParams['lines.linewidth'] = 1
    #mpl.rcParams['lines.markersize'] = 1
    mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 3
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.fontsize'] = 8
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677',  '#DDCC77',
                                        '#882255', '#AA4499'])
    mpl.rcParams['xtick.color'] = 'grey'
    mpl.rcParams['ytick.color'] = 'grey'
    mpl.rcParams['xtick.color'] = 'grey'
    mpl.rcParams['axes.edgecolor'] = 'grey'
    mpl.rcParams['axes.labelcolor'] = 'grey'
    mpl.rcParams['axes.grid'] = True
    mpl.rcParams['grid.linewidth'] = 0.3

    #mpl.rcParams['lines.linestyle'] = ''
    #mpl.rcParams['lines.marker'] = '.'
    #mpl.rcParams['lines.markersize'] = '1'

if __name__ == '__main__':

    import numpy as np

    standard_figure_settings_carina()

    y_1 = np.linspace(1,1,5)
    y_2 = np.linspace(1,2,5)
    y_3 = np.linspace(1,3,5)
    y_4 = np.linspace(1,4,5)
    y_5 = np.linspace(1,5,5)
    y_6 = np.linspace(1, 6, 5)
    y_7 = np.linspace(1, 7, 5)

    plt.plot(y_1)
    plt.plot(y_2)
    plt.plot(y_3)
    plt.plot(y_4)
    plt.plot(y_5)
    plt.plot(y_6)
    plt.plot(y_7)

    plt.xlabel('x axis')
    plt.xlabel('y axis')

    plt.show()