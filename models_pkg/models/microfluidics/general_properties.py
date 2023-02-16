import numpy as np

viscosity = 1*10**-3   #Ns/m^2  dynamic viscosity
h = 0.1e-3 #m
w = 3e-3 #,
flow_rate = 10/60 *1e-9 #m^3/s
density = 1000 #kg/m^3

def wall_shear_stress(viscosity, flow_rate,h,w):
    return 6*viscosity * flow_rate/ (h**2*w)


def characteristic_length(h,w):
    return 2 * h*w/(h+w)

def flow_speed(flow_rate,h,w):
    """calculates the flow speed in m/s"""
    return flow_rate/(h*w)

def reynolds_number(flow_rate,h,w,viscosity,density):
    return density/viscosity * flow_speed(flow_rate,h,w)*characteristic_length(h,w)


print(reynolds_number(flow_rate,h,w,viscosity,density))
print(wall_shear_stress(viscosity, flow_rate,h,w))