import plotly.graph_objs as go
import plotly.io as pio

import numpy as np
import matplotlib as mpl
# import matplotlib.pyplot as plt
# from matplotlib.colors import ListedColormap

def get_color_list(color = 'individual',concentration_list=None, color1=None, color2=None):

    if color == 'individual':
        return ['#0066cc', '#009999', '#9999ff', '#CC6677', '#DDCC77', '#882255', '#71CCD4', '#F4A15D', '#BF59A2', '#77C36D','#000089','#BF5425','#0A0A0A','#9D2DC2','#A0C9BF','#1AC984','#3828FA','#1CA9DD']
    if color == 'hemetron':
        return ['#861021', '#A0534E', '#AE6B62', '#D0A194', '#EED7D2', '#E8DFDF', '#CFC3C3', '#B4A7A7', '#9A8C8C', '#887878']
    if color == 'gradient':
        return generate_color_gradient(concentration_list, color1, color2)

def plotting_style(fig, color = 'individual',concentration_list=None, color1=None, color2=None):

    color_list = get_color_list(color,concentration_list,color1,color2)




    fig.update_layout(

        font=dict(
            family="Poppins",
            size=16,
            color="grey"
        ),
        legend=dict(
            font=dict(
                size=16,
                color="grey"
            ),
            bordercolor='rgba(0,0,0,0)'
        ),
        xaxis=dict(
            title=dict(
                font=dict(
                    size=16,
                    color="grey"
                )
            ),
            color="grey"
        ),
        yaxis=dict(
            title=dict(
                font=dict(
                    size=16,
                    color="grey"
                )
            ),
            color="grey"
        ),
        width=800,
        height=600,
        colorway=color_list
    )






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


# def generate_color_gradient(concentration_list, start_color, end_color):
#     """
#
#     :param concentration_list:
#     :param start_color: first color of the gradient in HEX
#     :param end_color: last color of the gradient in HEX
#     :return:
#     """
#     n = len(concentration_list)
#     if start_color==None:
#         start_color = '#f5bcbc'
#     if end_color==None:
#         end_color = '#360303'
#
#     start_rgb = np.array([int(start_color[i:i+2], 16) for i in (0, 2 ,4)])
#     end_rgb = np.array([int(end_color[i:i+2], 16) for i in (0, 2 ,4)])
#     r = np.linspace(start_rgb[0], end_rgb[0], n)
#     g = np.linspace(start_rgb[1], end_rgb[1], n)
#     b = np.linspace(start_rgb[2], end_rgb[2], n)
#     return ListedColormap(np.transpose(np.vstack((r,g,b)))/255)




if __name__ == '__main__':

    x = np.linspace(0, 10, 100)
    y = np.sin(x)


    fig = go.Figure()

    fig.add_trace(go.Scatter(x=x, y=y, mode='markers', marker=dict(size=3)))
    fig.add_trace(go.Scatter(x=x, y=2*y, mode='markers', marker=dict(size=3)))
    plotting_style(fig, color ='gradient',concentration_list=[1,2,3])
    pio.write_html(fig, file='interactive_plot.html', auto_open=True)

