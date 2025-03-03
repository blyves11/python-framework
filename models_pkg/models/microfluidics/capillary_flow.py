import numpy as np


surface_tension = 72.8*10**-3 #N/m
contact_angle_top       = 40/180*np.pi
contact_angle_left      = 40/180*np.pi
contact_angle_right     = 40/180*np.pi
contact_angle_bottom    = 115/180*np.pi
channel_height = 0.1 * 10**-3
channel_width = 1 * 10**-3
viscosity = 1*10**-3   #Ns/m^2  dynamic viscosity

def capillay_pressure(h,w,surface_tension,contact_angle_top,contact_angle_bottom,contact_angle_left,contact_angle_right):
    return  - surface_tension*((np.cos(contact_angle_top)+np.cos(contact_angle_bottom))/h+(np.cos(contact_angle_left)+np.cos(contact_angle_right))/w)



def flow_resistance(L,h,w,viscosity):
    "according to juncker paper without viscosity units Ns/m^5"

    return 12 *viscosity* L/(h**3 * w) *(1 - 0.63 * h/w)**-1


def flow_resistance2(L,h,w):
    """according to delamarche paper"""
    return (1/12 * (1+5/6*h/w)*(h*w*(h*w/(h+w))**2)/(L))**-1


def pressure_bar(flow_speed_ulpermin, resistance):
    """si is pascal, bar is 10e-5 pascal"""
    flow_speed_SI = flow_speed_ulpermin * 1/(60*1e9)
    return flow_speed_SI*resistance * 1e-5




resistance = flow_resistance(100e-3,channel_height,channel_width,viscosity)



flow_speed_ulpermin = 2000#m^3/s


print(pressure_bar(flow_speed_ulpermin, resistance))



#c_top,contact_angle_bottom,contat_angle_left,contact_angle_right))