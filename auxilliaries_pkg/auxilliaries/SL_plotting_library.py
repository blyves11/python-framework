import matplotlib as mpl
import matplotlib.pylab as plt


def SL_figure_settings(figsize_x = 8.5, figsize_y = 8.5, markersize = 0.5):
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    # print(mpl.rcParams.keys())

    mpl.rcParams['legend.loc'] = 'best'
    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['legend.framealpha'] = 1
    mpl.rcParams['legend.facecolor'] = 'inherit'
    mpl.rcParams['legend.edgecolor'] = 'black'
    mpl.rcParams['legend.fancybox'] = False
    mpl.rcParams['legend.shadow'] = False
    mpl.rcParams['legend.numpoints'] = 1
    mpl.rcParams['legend.scatterpoints'] = 1
    mpl.rcParams['legend.markerscale'] = 1.0
    mpl.rcParams['legend.fontsize'] = 8
    mpl.rcParams['legend.title_fontsize'] = 'None'

    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = markersize

    mpl.rcParams['font.family'] = 'serif'
    mpl.rcParams['font.serif'] = 'Times New Roman'
    mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 8

    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True

    mpl.rcParams['axes.spines.right'] = True
    mpl.rcParams['axes.spines.top'] = True
    mpl.rcParams['axes.linewidth'] = 0.4
    mpl.rcParams['axes.labelpad'] = 4.0
    # axes.labelpad       : 4.0     ## space between label and axis
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677',  '#DDCC77',
                                        '#882255', '#FF967F', '#DAF7A6', '#FF33FB', '#969696', '#33F4FF', '#0A0A0A'])
    mpl.rcParams['axes.edgecolor'] = 'black'
    mpl.rcParams['axes.labelcolor'] = 'black'

    mpl.rcParams['xtick.color'] = 'grey'
    mpl.rcParams['xtick.labelsize'] = 6
    mpl.rcParams['xtick.major.size'] = 3.5
    mpl.rcParams['xtick.minor.size'] = 2
    mpl.rcParams['xtick.major.width'] = 0.4
    mpl.rcParams['xtick.minor.width'] = 0.2
    mpl.rcParams['ytick.color'] = 'grey'
    mpl.rcParams['ytick.labelsize'] = 6
    mpl.rcParams['ytick.major.size'] = 3.5
    mpl.rcParams['ytick.minor.size'] = 2
    mpl.rcParams['ytick.major.width'] = 0.4
    mpl.rcParams['ytick.minor.width'] = 0.2

    # xtick.major.size     : 3.5    ## major tick size in points
    # xtick.minor.size     : 2      ## minor tick size in points
    # xtick.major.width    : 0.8    ## major tick width in points
    # xtick.minor.width    : 0.6    ## minor tick width in points

    mpl.rcParams['grid.color'] = 'black'
    mpl.rcParams['grid.linestyle'] = '--'
    mpl.rcParams['grid.linewidth'] = 0.2
    mpl.rcParams['grid.alpha'] = 0.6

def transparent_color_settings():
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc22'])

def gradient_color_settings():
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#540144', '#600E45', '#6D1D46', '#7A2C47',  '#803843',
                                        '#86463F', '#8B513B', '#8C5C36', '#8D6731', '#8E712C',
                                        '#8E7C28', '#8D8724', '#8D9121', '#899B23', '#84A525',
                                        '#80AE29', '#75B83C', '#6BC14E', '#60C961', '#4FD07C',
                                        '#3ED797', '#31DDB0', '#2DE0CB', '#28E4EA', '#25E7FD'])

if __name__ == '__main__':

    import numpy as np

    SL_figure_settings()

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