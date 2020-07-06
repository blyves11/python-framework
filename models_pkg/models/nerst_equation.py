import numpy as np
import auxilliaries.constants as constants

def nerst_eqution(equilibrium_potential, applied_potential, c_o, z):
    c_r = np.exp((equilibrium_potential- applied_potential) *z * constants.farday_coonstant/(constants.R * T)) * c_o
