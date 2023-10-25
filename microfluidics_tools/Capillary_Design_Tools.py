import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import auxilliaries.plotting_library as pl
from Ploting import capillary_velocity


eta = 0.001     # Dynamic viscosity of water
gamma = 72e-3   # surface tension of water at room temperature

h = 80e-6
w = 3e-3
t = np.linspace(0.1, 300, 50000)

path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\230425_Velocity_Measurements\Capillary_Velocity.xlsx'
# path_xlsx = 'C:\work\Master_Thesis\Data\Velocity_Capillary\Capillary_Velocity.xlsx'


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


def cap_resistance_plot (t, h, w_list, l_list = None, eta = eta, y_limit = None, x_limit = None):
    plt.tight_layout()
    pl.figure_settings_documentation()

    for widths in w_list:
        P = abs(pressure(np.deg2rad(95), np.deg2rad(5), np.deg2rad(95), np.deg2rad(95), w=widths, h=h))
        Q = capillary_speed(P, meniscus_length(P, t , w=widths, h=h), w=widths, h=h)*widths*h
        p = plt.plot(t, P/Q, label = str(widths*1000) + 'mm_width')
        line_color = p[0].get_color()
        plt.hlines(y=12*eta*l_list[w_list.index(widths)]/(widths*h**3), xmin=0, xmax=t[-1], linestyles= '-.',
                   label= str(l_list[w_list.index(widths)]*1000) + 'mm_max', colors = line_color, linewidths = 1.5)

    plt.xlabel('time[s]')
    plt.ylabel(r'Resistance $[ \frac{Pa\cdot s}{m^3}]$')
    plt.legend(loc = 'lower right', fontsize="10")
    plt.tight_layout()
    plt.ylim([0, y_limit])
    plt.xlim([0, x_limit])

    # plt.show()

def plot_capillary(start_angle, stop_angle, step_size, x_limit = None, y_limit = None,  t=t, x_mode='time'
                   , y_mode='velocity', w=w, h=h, data_path = None, keyword = None):
    plt.tight_layout()
    pl.figure_settings_documentation()

    if data_path is not None:
        capillary_velocity(data_path, keyword = keyword )

    R = np.linspace(1, 0, stop_angle-start_angle)
    G = 0
    B = np.linspace(0, 1, stop_angle-start_angle)


    for i in range (start_angle, stop_angle, step_size):
        # print(i)
        angle = np.deg2rad(i)
        # P = abs(pressure(angle, angle, np.deg2rad(95), np.deg2rad(95))) - (gamma*4/1.25e-3)
        #P = abs(pressure(angle, angle, np.deg2rad(95), np.deg2rad(95), w=w, h=h))
        P = -pressure(np.deg2rad(5), np.deg2rad(95), np.deg2rad(95), np.deg2rad(95), w=w, h=h)
        print(P)

        if P < 0:
            L = meniscus_length(0, t, w=w, h=h)
        else:
            L = meniscus_length(P, t, w=w, h=h)

        if x_mode == 'time':
            x_axis = t
            plt.xlabel('time [s]')
            # plt.vlines(time_to_travel(P, l = 0.05), 0, 100)
        elif x_mode == 'length':
            x_axis = L
            plt.xlabel('distance [m]')
        else:
            raise Exception('invalid x_Mode')

        if y_mode == 'velocity':
            y_axis = capillary_speed(P,L, w=w, h=h)*1000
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
        # plt.legend(loc = 'lower right', fontsize="10")

    plt.grid()
    plt.ylim([0,y_limit])
    plt.xlim([0,x_limit])

    # plt.show()

plot_capillary(85,90,1,x_limit= 0.16, y_limit = 10 ,x_mode= 'length', y_mode= 'velocity',
data_path=path_xlsx, keyword= 'ITO_80um_3.0mm_60PCt0', h = 80e-6)
# plot_capillary(80,81,1,x_limit= 30, y_limit = 100 ,x_mode= 'time', y_mode= 'length')
# plot_capillary(10,81,10,x_limit= 120, y_limit = 50 ,x_mode= 'time', y_mode= 'length', w = 3e-3, h = 80e-6)
# plot_capillary(80,81,1,x_limit= 15, y_limit = 100 ,x_mode= 'time', y_mode= 'length', w = 3e-3, h = 80e-6, data_path= None)
plt.show()

# print(time_to_travel(P=abs(P), l = 0.05))



# cap_resistance_plot(t,h,[1e-3,2e-3], l_list=[15e-3, 35e-3], y_limit= 0.8e12, x_limit= 4)