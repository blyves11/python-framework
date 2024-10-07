import matplotlib as mpl
import matplotlib.font_manager as font_manager
import os
import numpy as np
from pathlib import Path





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

def figure_settings_documentation(figsize_x = 8.4, figsize_y = 6.35, colorscheme = 'individual', concentration_list=None, color1=None, color2=None):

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

    wd = Path(__file__).parents[1]
    font_dir = os.path.join(str(wd) + r'\auxilliaries_pkg\auxilliaries', 'Poppins')

    for font in font_manager.findSystemFonts(font_dir):
        font_manager.fontManager.addfont(font)

    mpl.rcParams['legend.frameon'] = False
    mpl.rcParams['axes.linewidth'] = 0.5
    mpl.rcParams['grid.linewidth'] = 0.5
    mpl.rcParams['lines.linewidth'] = 1
    mpl.rcParams['lines.linestyle'] = '-'
    mpl.rcParams['lines.marker'] = '.'
    mpl.rcParams['lines.markersize'] = 3
    mpl.rcParams['font.family'] = 'Poppins'
    mpl.rcParams['figure.dpi'] = 300

    # x-axis
    mpl.rcParams['xtick.major.size']= 3
    mpl.rcParams['xtick.major.width']= 0.5
    mpl.rcParams['xtick.minor.size']= 1.5
    mpl.rcParams['xtick.minor.width']= 0.5
    # y-axis
    mpl.rcParams['ytick.major.size']= 3
    mpl.rcParams['ytick.major.width']= 0.5
    mpl.rcParams['ytick.minor.size']= 1.5
    mpl.rcParams['ytick.minor.width']= 0.5

    mpl.rcParams['xtick.labelsize'] = 7
    mpl.rcParams['ytick.labelsize'] = 7
    mpl.rcParams['axes.labelsize'] = 7
    mpl.rcParams['legend.fontsize'] = 7
    mpl.rcParams['font.size'] = 7


    mpl.rcParams['figure.figsize'] = figsize_x_inch, figsize_y_inch
    mpl.rcParams['axes.spines.right'] = False
    mpl.rcParams['axes.spines.top'] = False
    mpl.rcParams['axes.labelpad'] = 0
    mpl.rcParams['figure.autolayout'] = True
    mpl.rcParams['legend.markerscale'] = 3

    if colorscheme == 'individual':
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#71CCD4', '#F4A15D', '#BF59A2', '#77C36D','#000089','#BF5425','#0A0A0A','#9D2DC2','#A0C9BF','#1AC984','#3828FA','#1CA9DD' ])
    if colorscheme == 'hemetron':
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color = ['#861021', '#A0534E', '#AE6B62', '#D0A194', '#EED7D2', '#E8DFDF', '#CFC3C3', '#B4A7A7', '#9A8C8C', '#887878'])
    if colorscheme == 'gradient':
        mpl.rcParams['axes.prop_cycle'] = mpl.cycler('color', generate_color_gradient(concentration_list, color1, color2))

    mpl.rcParams['text.color'] = '#5A5A5A'
    mpl.rcParams['ytick.color'] = '#5A5A5A'
    mpl.rcParams['xtick.color'] = '#5A5A5A'
    mpl.rcParams['axes.edgecolor'] = '#5A5A5A'
    mpl.rcParams['axes.labelcolor'] = '#5A5A5A'
