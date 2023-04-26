import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import auxilliaries.plotting_library as pl


eta = 0.001     # Dynamic viscosity of water
gamma = 72e-3   # surface tension of water at room temperature

h = 80e-6
w = 1.5e-3
t = np.linspace(0.1, 300, 50000)

path_xlsx = r'C:\work\Master_Thesis\Data\Velocity_Capillary\Capillary_Velocity.xlsx'

def pressure (t, b, l ,r, gamma = gamma, w = w, h = h):
    # return - gamma*(((np.cos(t) + np.cos(b))/h)+((np.cos(l) + np.cos(r))/w))/9
    return - gamma*(((np.cos(t) + np.cos(b))/h)+((np.cos(l) + np.cos(r))/w))

def meniscus_length (P, t, h= h, eta = eta, w = w):
    return h*np.sqrt(P/(6*eta)*(1-(0.63*h/w))*t)


def capillary_speed (P, L, h = h, w = w, eta = eta):
    return (h**2)*P/(12*eta*L)*(1-(0.63*h/w))

def time_to_travel(P, l , eta = eta, w=w,h=h):
    C_g = 1/8*(h*w/(h+w))**2
    return (eta*l**2)/(2*P*C_g)


def plot_capillary(start_angle, stop_angle, step_size, x_limit = None, y_limit = None,  t=t, x_mode='time', y_mode='velocity', w=w, h=h, data_path = None):
    plt.tight_layout()
    pl.figure_settings_documentation(colorscheme='hemetron')

    if data_path is not None:
        df = pd.read_excel(data_path)
        y = df['Distance_mm']
        x = df.iloc[:, 1:]
        for columns in list(x.columns):
            plt.scatter(x[columns], y)
    R = np.linspace(1, 0, stop_angle-start_angle)
    G = 0
    B = np.linspace(0, 1, stop_angle-start_angle)


    for i in range (start_angle, stop_angle, step_size):
        # print(i)
        angle = np.deg2rad(i)
        P = abs(pressure(angle,angle,angle,angle))
        L = meniscus_length(P, t)

        if x_mode == 'time':
            x_axis = t
            plt.xlabel('time [s]')
            plt.vlines(time_to_travel(P, l = 0.05), 0, 100)
        elif x_mode == 'length':
            x_axis = L
            plt.xlabel('distance [m]')
        else:
            raise Exception('invalid x_Mode')

        if y_mode == 'velocity':
            y_axis = capillary_speed(P,L)*1000
            plt.ylabel('Velocity [mm/s]')
        elif y_mode == 'volume':
            y_axis = L*w*h*10**9
            plt.ylabel('Volume $[\mu l]$')
        elif y_mode == 'length':
            y_axis = L*1000
            plt.ylabel('length [mm]')
        else:
            raise Exception('invalid y_Mode')

        plt.tight_layout()
        plt.plot(x_axis, y_axis , label = str(i) + '$^\circ$' , color = [R[i-start_angle], G, B[i-start_angle]], alpha = 0.5)
        plt.legend(bbox_to_anchor=(1.25, 0.6),loc= 'right')

    plt.grid()
    plt.ylim([0,y_limit])
    plt.xlim([0,x_limit])

    plt.show()

plot_capillary(5,6,1,x_limit= 3, y_limit = 50 ,x_mode= 'time', y_mode= 'length', data_path=path_xlsx)
# plot_capillary(40,70,5,x_limit= 30, y_limit = 55 ,x_mode= 'time', y_mode= 'length')

angle = np.deg2rad(85)
# print(time_to_travel(P=abs(P), l = 0.05))
