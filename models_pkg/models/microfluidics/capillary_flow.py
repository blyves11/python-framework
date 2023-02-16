import numpy as np


surface_tension = 72.8*10**-3 #N/m
contact_angle_top       = 40/180*np.pi
contact_angle_left      = 40/180*np.pi
contact_angle_right     = 40/180*np.pi
contact_angle_bottom    = 115/180*np.pi
channel_height = 0.1 * 10**-3
channel_width = 3 * 10**-3
viscosity = 1*10**-3   #Ns/m^2  dynamic viscosity

def capillay_pressure(h,w,surface_tension,contact_angle_top,contact_angle_bottom,contact_angle_left,contact_angle_right):
    return  - surface_tension*((np.cos(contact_angle_top)+np.cos(contact_angle_bottom))/h+(np.cos(contact_angle_left)+np.cos(contact_angle_right))/w)

def flow_resistance(L,h,w):
    "according to juncker paper without viscosity"
    return 12 * L/(h**3 * w) *(1 - 0.63 * h/w)**-1


def flow_resistance2(L,h,w):
    "according to delamarche paper"
    return (1/12 * (1+5/6*h/w)*(h*w*(h*w/(h+w))**2)/(L))**-1

resistance = flow_resistance(20e-3,channel_height,channel_width)
print("flow_resistance",resistance,'\n')

#capillary pressur of pumps in IBM paper
resistance = (3.6 * 10**14)
flow_rate = 2 * 10**-9 * 10**-3 #m^3/s
print("capillary pressure from flow",flow_rate * viscosity * resistance)

print(capillay_pressure(0.03e-3,0.15e-3,surface_tension,contact_angle_top,contact_angle_bottom,contact_angle_left,contact_angle_right))
contact_angle_top       = 89/180*np.pi
contact_angle_left      = 31/180*np.pi
contact_angle_right     = 31/180*np.pi
contact_angle_bottom    = 31/180*np.pi
print(capillay_pressure(0.2e-3,0.2e-3,surface_tension,contact_angle_top,contact_angle_bottom,contact_angle_left,contact_angle_right))