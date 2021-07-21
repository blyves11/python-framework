import matplotlib as mpl
import matplotlib.pylab as plt


def standard_figure_settings(figsize_x = 8.5, figsize_y = 8.5, markersize = 0.5):
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    #print(mpl.rcParams.keys())

    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = markersize
    #mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 8
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.fontsize'] = 'xx-small'
    # mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#540144', '#600E45', '#6D1D46', '#7A2C47',  '#803843',
    #                                     '#86463F', '#8B513B', '#8C5C36', '#8D6731', '#8E712C',
    #                                     '#8E7C28', '#8D8724', '#8D9121', '#899B23', '#84A525',
    #                                     '#80AE29', '#75B83C', '#6BC14E', '#60C961', '#4FD07C',
    #                                     '#3ED797', '#31DDB0', '#2DE0CB', '#28E4EA', '#25E7FD'])
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#AA4499', '#A9FF33', '#FF33FB', '#FF9C33', '#33F4FF', '#0A0A0A'])
    mpl.rcParams['xtick.color'] = 'black'
    mpl.rcParams['ytick.color'] = 'black'
    mpl.rcParams['xtick.color'] = 'black'
    mpl.rcParams['axes.edgecolor'] = 'black'
    mpl.rcParams['axes.labelcolor'] = 'black'

    # mpl.rcParams['lines.linestyle'] = ''
    # mpl.rcParams['lines.markersize'] ='15'

    mpl.rcParams['font.family'] = 'serif'
    mpl.rcParams['font.serif'] = 'Computer Modern'
    mpl.rcParams['text.usetex'] = True


def standard_figure_settings_grid(figsize_x = 8.5, figsize_y = 8.5, markersize = 0.5):
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    #print(mpl.rcParams.keys())

    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = markersize
    #mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 8
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.fontsize'] = 'xx-small'
    # mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#540144', '#600E45', '#6D1D46', '#7A2C47',  '#803843',
    #                                     '#86463F', '#8B513B', '#8C5C36', '#8D6731', '#8E712C',
    #                                     '#8E7C28', '#8D8724', '#8D9121', '#899B23', '#84A525',
    #                                     '#80AE29', '#75B83C', '#6BC14E', '#60C961', '#4FD07C',
    #                                     '#3ED797', '#31DDB0', '#2DE0CB', '#28E4EA', '#25E7FD'])
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#AA4499', '#A9FF33', '#FF33FB', '#FF9C33', '#33F4FF', '#0A0A0A'])
    mpl.rcParams['xtick.color'] = 'black'
    mpl.rcParams['ytick.color'] = 'black'
    mpl.rcParams['xtick.color'] = 'black'
    mpl.rcParams['axes.edgecolor'] = 'black'
    mpl.rcParams['axes.labelcolor'] = 'black'

    # added by me
    mpl.rcParams['axes.grid'] = True
    mpl.rcParams['grid.linewidth'] = 0.5
    mpl.rcParams['grid.color'] = '#d1d1d1'

    # possible settings for the grid
    # 'axes.grid': False,
    # 'axes.grid.axis': 'both',
    # 'axes.grid.which': 'major',
    #
    # 'grid.alpha': 1.0,
    # 'grid.color': '#b0b0b0',
    # 'grid.linestyle': '-',
    # 'grid.linewidth': 0.8,

    mpl.rcParams['font.family'] = 'serif'
    mpl.rcParams['font.serif'] = 'Computer Modern'
    mpl.rcParams['text.usetex'] = True

    # mpl.rcParams['lines.linestyle'] = ''
    # mpl.rcParams['lines.markersize'] ='15'




def standard_figure_settings_no_lines(figsize_x = 8.5, figsize_y = 8.5, markersize = 5):
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    # print(mpl.rcParams.keys())


    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = markersize
    mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 8
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.fontsize'] = 8
    # mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#540144', '#600E45', '#6D1D46', '#7A2C47',  '#803843',
    #                                     '#86463F', '#8B513B', '#8C5C36', '#8D6731', '#8E712C',
    #                                     '#8E7C28', '#8D8724', '#8D9121', '#899B23', '#84A525',
    #                                     '#80AE29', '#75B83C', '#6BC14E', '#60C961', '#4FD07C',
    #                                     '#3ED797', '#31DDB0', '#2DE0CB', '#28E4EA', '#25E7FD'])
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#AA4499', '#A9FF33', '#FF33FB', '#FF9C33', '#33F4FF', '#0A0A0A'])
    mpl.rcParams['xtick.color'] = 'grey'
    mpl.rcParams['ytick.color'] = 'grey'
    mpl.rcParams['xtick.color'] = 'grey'
    mpl.rcParams['axes.edgecolor'] = 'grey'
    mpl.rcParams['axes.labelcolor'] = 'grey'

    mpl.rcParams['lines.linestyle'] = ''



def figure_settings_only_data(figsize_x = 8.5, figsize_y = 8.5, markersize = 0):

    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    # print(mpl.rcParams.keys())


    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = markersize
    mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 8
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.fontsize'] = 8
    # mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#540144', '#600E45', '#6D1D46', '#7A2C47',  '#803843',
    #                                     '#86463F', '#8B513B', '#8C5C36', '#8D6731', '#8E712C',
    #                                     '#8E7C28', '#8D8724', '#8D9121', '#899B23', '#84A525',
    #                                     '#80AE29', '#75B83C', '#6BC14E', '#60C961', '#4FD07C',
    #                                     '#3ED797', '#31DDB0', '#2DE0CB', '#28E4EA', '#25E7FD'])
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#AA4499', '#A9FF33', '#FF33FB', '#FF9C33', '#33F4FF', '#0A0A0A'])
    mpl.rcParams['xtick.bottom'] = False
    mpl.rcParams['ytick.left'] = False
    mpl.rcParams['xtick.labelbottom'] = False
    mpl.rcParams['ytick.labelleft'] = False
    mpl.rcParams['axes.edgecolor'] = 'grey'
    mpl.rcParams['axes.labelcolor'] = 'grey'

    mpl.rcParams['lines.linestyle'] = '-'


def figure_set_business(figsize_x = 8.5, figsize_y = 8.5, markersize = 2, colorsetlength="m"):  # "s", "m", "l" or "xl" for color set length
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    # print(mpl.rcParams.keys())


    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.marker'] = 'o'   # s, P, X, D, ^
    mpl.rcParams['lines.markersize'] = markersize
    mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.size'] = 8
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 300
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.fontsize'] = 8
    # mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#540144', '#600E45', '#6D1D46', '#7A2C47',  '#803843',
    #                                     '#86463F', '#8B513B', '#8C5C36', '#8D6731', '#8E712C',
    #                                     '#8E7C28', '#8D8724', '#8D9121', '#899B23', '#84A525',
    #                                     '#80AE29', '#75B83C', '#6BC14E', '#60C961', '#4FD07C',
    #                                     '#3ED797', '#31DDB0', '#2DE0CB', '#28E4EA', '#25E7FD'])
    if colorsetlength == "s":  # s for short color set
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color = ['#861021', '#D0A194', '#CFC3C3', '#887878'])
    elif colorsetlength == "m":  # m for medium color set
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color = ['#861021', '#A0534E', '#D0A194', '#CFC3C3', '#9F8F8F', '#786464']) + mpl.cycler(marker = ['^', 'D' ,'o' ,'^', 'D' ,'o'])
    elif colorsetlength == "l":  # l for long color set
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color = ['#861021', '#A0534E', '#AE6B62', '#D0A194', '#CFC3C3', '#B4A7A7', '#9A8C8C', '#887878']) +  mpl.cycler(marker = ['^', 'D', 'p', 'o', '^', 'D', 'p', 'o'])
    else: # xl (or anything) for extra long color set
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color = ['#861021', '#A0534E', '#AE6B62', '#D0A194', '#EED7D2', '#E8DFDF', '#CFC3C3', '#B4A7A7', '#9A8C8C', '#887878']) +  mpl.cycler(marker = ['^', 'D', 'p', 'o', '+',  '^', 'D', 'p', 'o', '+'])


    # mpl.rcParams['xtick.color'] = '#887878'
    # mpl.rcParams['ytick.color'] = '#887878'
    mpl.rcParams['axes.edgecolor'] = '#887878'
    mpl.rcParams['axes.labelcolor'] = '#887878'

    mpl.rcParams['lines.linestyle'] = ''


if __name__ == '__main__':

    import numpy as np

    standard_figure_settings()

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