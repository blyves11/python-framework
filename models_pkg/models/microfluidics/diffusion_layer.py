import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erf

width = 2e-3  # m
height = 90e-6  # m
Q = np.linspace(0.1e-9/60, 10e-9 / 60)  # m^3/s
D = 1e-9
Qul_min= Q*10**9*60
WE_length = 1.8e-3 #m
ratio = WE_length/height

peclet_number_H = Q / (D * width)
plt.plot(Qul_min, peclet_number_H)
plt.loglog()
plt.show()

# peclet_number_s = 6*ratio**2/peclet_number_H
# plt.plot(Qul_min, peclet_number_s)

plt.plot(Qul_min,peclet_number_H/ratio)

plt.loglog()
plt.show()
