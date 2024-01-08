import matplotlib as mpl
import matplotlib.pylab as plt
import matplotlib.font_manager as font_manager
import numpy as np
import glob,os



def figure_settings_documentation(figsize_x = 13, figsize_y = 8, colorscheme = 'individual', concentration_list=None, color1=None, color2=None):

    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    :param colorscheme: which colorscheme to use: individual (easy to distinguish), hemetron (hemetron colors), gradient (for continuous color gradient)
    :param color1: starting color of gradient (pale pink, if not specified)
    :param color2: ending color of gradient (dark red/purple, if not specified)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    # print(mpl.rcParams.keys())

    wd = os.path.abspath(os.path.dirname(__file__))
    font_dir = os.path.join(wd, 'Poppins')

    for font in font_manager.findSystemFonts(font_dir):
        font_manager.fontManager.addfont(font)

    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 0.3
    mpl.rcParams['lines.linestyle'] = ''
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = 3
    # mpl.rcParams['font.sans-serif'] = 'Arial'
    mpl.rcParams['font.family'] = 'Poppins'
    mpl.rcParams['axes.labelsize'] = 16
    mpl.rcParams['xtick.labelsize'] = 16
    mpl.rcParams['ytick.labelsize'] = 16
    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.dpi'] = 600
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.markerscale'] = 3
    # print(mpl.rcParams.keys())
    mpl.rcParams['text.color'] = 'grey'
    mpl.rcParams['legend.fontsize'] = 16

    if colorscheme == 'individual':
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#71CCD4', '#F4A15D', '#BF59A2', '#77C36D','#000089','#BF5425','#0A0A0A','#9D2DC2','#A0C9BF','#1AC984','#3828FA','#1CA9DD' ])
    if colorscheme == 'hemetron':
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color = ['#861021', '#A0534E', '#AE6B62', '#D0A194', '#EED7D2', '#E8DFDF', '#CFC3C3', '#B4A7A7', '#9A8C8C', '#887878'])
    if colorscheme == 'gradient':
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', generate_color_gradient(concentration_list, color1, color2))

    mpl.rcParams['ytick.color'] = 'grey'
    mpl.rcParams['xtick.color'] = 'grey'
    mpl.rcParams['axes.edgecolor'] = 'grey'
    mpl.rcParams['axes.labelcolor'] = 'grey'


def generate_color_gradient(concentration_list, start_color, end_color):
    """

    :param concentration_list:
    :param start_color: first color of the gradient in HEX
    :param end_color: last color of the gradient in HEX
    :return:
    """
    if start_color==None:
        start_color = '#f5bcbc'
    if end_color==None:
        end_color = '#360303'
    c1 = mpl.colors.to_rgb(start_color)
    c2 = mpl.colors.to_rgb(end_color)
    n=len(np.unique(concentration_list))
    mix_pcts = [x/(n-1) for x in range(n)]
    rgb_colors = [((1-mix)*np.array(c1) + (mix*np.array(c2))) for mix in mix_pcts]
    hex_colors=[mpl.colors.to_hex(item) for item in rgb_colors]
    return np.roll(hex_colors,1) #roll necessary because of the way plotting function is implemented









def standard_figure_settings2(figsize_x = 8.5, figsize_y = 8.5, markersize = 0.5):
    standard_figure_settings_no_lines(figsize_x = figsize_x, figsize_y = figsize_y , markersize = markersize)
    mpl.rcParams['lines.markeredgecolor']='auto'


def standard_figure_settings(figsize_x = 8.5, figsize_y = 8.5, markersize = 0.5):
    """
    :param figsize_x: size of the figure in cm (default 8.5 cm)
    :param figsize_y: size of the figure in cm (default 8.5 cm)
    """

    figsize_x_inch = figsize_x /2.54
    figsize_y_inch = figsize_y /2.54
    # print(mpl.rcParams.keys())


    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['lines.linewidth'] = 0.3
    # mpl.rcParams['lines.marker'] = '.'
    # mpl.rcParams['lines.markersize'] = markersize
    mpl.rcParams['font.sans-serif'] = 'Arial'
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
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#71CCD4', '#F4A15D', '#BF59A2', '#77C36D','#000089','#BF5425','#0A0A0A'])

    # mpl.rcParams['xtick.color'] = 'grey'
    # mpl.rcParams['ytick.color'] = 'grey'
    # mpl.rcParams['xtick.color'] = 'grey'
    # mpl.rcParams['axes.edgecolor'] = 'grey'
    # mpl.rcParams['axes.labelcolor'] = 'grey'

    mpl.rcParams['lines.linestyle'] = '-'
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
    mpl.rcParams['lines.markeredgecolor']='none'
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
    mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#71CCD4', '#F4A15D', '#BF59A2', '#77C36D','#000089','#BF5425','#0A0A0A', '#C1D849','#004945','#000547','#684A64'])
    # mpl.rcParams['xtick.color'] = 'grey'
    # mpl.rcParams['ytick.color'] = 'grey'
    # mpl.rcParams['xtick.color'] = 'grey'
    # mpl.rcParams['axes.edgecolor'] = 'grey'
    # mpl.rcParams['axes.labelcolor'] = 'grey'

    mpl.rcParams['lines.linestyle'] = ''
    mpl.rcParams["errorbar.capsize"] = 10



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
    mpl.rcParams['axes.spines.right'] = True
    mpl.rcParams['axes.spines.top'] = True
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
    mpl.rcParams['lines.linestyle'] = ''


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

    figure_settings_documentation(colorscheme = 'hemetron')

    y_1 = np.linspace(1,1,5)
    y_2 = np.linspace(1,2,5)
    y_3 = np.linspace(1,3,5)
    y_4 = np.linspace(1,4,5)
    y_5 = np.linspace(1,5,5)
    y_6 = np.linspace(1, 6, 5)
    y_7 = np.linspace(1, 7, 5)
    y_8 = np.linspace(1, 8, 5)
    y_9 = np.linspace(1, 9, 5)
    y_10 = np.linspace(1, 10, 5)
    y_11 = np.linspace(1, 11, 5)
    y_12 = np.linspace(1, 12, 5)
    y_13 = np.linspace(1, 13, 5)


    plt.plot(y_1)
    plt.plot(y_2)
    plt.plot(y_3)
    plt.plot(y_4)
    plt.plot(y_5)
    plt.plot(y_6)
    plt.plot(y_7)
    plt.plot(y_8)
    plt.plot(y_9)
    plt.plot(y_10)
    plt.plot(y_11)
    plt.plot(y_12)
    plt.plot(y_13)
#   x = np.linspace (1,40,1000)
#    y = np.sin(x)/2*3+2
#    plt.plot(x,y,markersize = 0, linestyle = '-',linewidth = 3, color = '#CC6677')
 # plt.ylim([0,4])

    plt.xlabel('x axis')
    plt.xlabel('y axis')

    plt.show()