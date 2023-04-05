import numpy as np



k_B = 1.38e-23 # J/K
T = 293 # K
dynamic_viscosity = 1e-3 #Pa *s
Avogadro = 6.022e23 #1/mol
r_epitope = 5e-9


def diffusion_coef(r):
    return k_B * T / (6 *np.pi*dynamic_viscosity *r)


def collision_cross_section(r_1,r_2):
    return np.pi * (r_1 + r_2)**2

def reactive_surface_fraction(r_1, r_2, r_epitope):
    return np.pi * r_epitope**2/(4 * np.pi * r_1**2)# * np.pi * r_epitope**2/(4 * np.pi * r_1**2)


def collision_frequency1(r_1, r_2, C_1, C_2):
    return 1000 * Avogadro * 4 * np.pi * (r_1+r_2) * (diffusion_coef(r_1) + diffusion_coef(r_2)) *C_1 * C_2

def collision_frequency(r_1, r_2, C_1, C_2):
    return (1000 * Avogadro)**(4/3)* 8/np.pi * collision_cross_section(r_1,r_2) * reactive_surface_fraction(r_1,r_2,r_epitope) \
           * (diffusion_coef(r_1) + diffusion_coef(r_2))  * (C_1 + C_2)**(1/3)*C_1*C_2

r_1 = 25e-9
r_2 = 1.4e-6

C_1 = 1.6e-12
C_2 = 0.1e-12
print(reactive_surface_fraction(r_1,r_2,r_epitope))
print('collision_frequency_fraction',collision_frequency1(r_1, r_2, C_1, C_2) /C_1)
print('collision_frequency_fraction',collision_frequency(r_1, r_2, C_1, C_2) /C_1)