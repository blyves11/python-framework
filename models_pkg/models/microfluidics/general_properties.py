import numpy as np
import matplotlib.pyplot as plt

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


def resistance_rectangualar(L,h,w,viscosity):
    """h<<w"""
    return 12 * viscosity * L /(1-0.63*(h/w))*1/(h**3*w)




print(reynolds_number(flow_rate,h,w,viscosity,density))
print(wall_shear_stress(viscosity, flow_rate,h,w))

h = 0.081e-3
w = 1e-3
L = np.sqrt(3.177**2+1.827**2)*1e-3
print("length", L)
flow_speed = 5e-9/60 #m^3/s
print("resistnace: ", resistance_rectangualar(L,h,w,viscosity))
print("pressusre channel: ", flow_speed*resistance_rectangualar(L,h,w,viscosity))
print("pressusre liquid: ", 1000* 9.81* 5e-3)
w = np.linspace(0.1,2,100)
plt.plot(w, resistance_rectangualar(L,h,w,viscosity))
plt.show()