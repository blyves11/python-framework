import numpy as np
import matplotlib.pyplot as plt


h = 81e-6 #m
w = 2e-3  #m
L = 5e-3  #m
z = 1
N_a = 6.0221408e23 #1/mol
c = 0.1 #mol/L
n = z*c*1e3*N_a #units/m^3

mu_potassium = 7.61 *10**(-8) #m^2/Vs#  10**4 #cm2/Vs
mu_ioidide = 7.96*10**(-8)  #m^2/Vs      10**4 #cm2/Vs

def condictivity(n, mu):
    """1/m^3 * m^2/Vs * C = C/(mVs)"""
    return n * mu * 1.602176634*10**(-19)

def resistance(L,h,w,rho):
    """mVs/C * m / (m^2) = Vs/c"""
    return rho*L/(h*w)


sigma_pot = condictivity(n, mu_potassium)
sigma_iod = condictivity(n, mu_ioidide)

sigma_tot = sigma_pot+sigma_iod

rho = 1/sigma_tot

R = resistance(L,h,w,rho)

print(R, ' Ohm')

