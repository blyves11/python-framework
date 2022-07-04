import numpy as np
import matplotlib.pylab as plt


k_s_list = np.logspace(1,10,10) #electron transfer rate
V = np.linspace(0,1,100) #overpotential
z = 1 #number of electrodes trnasfered
alpha = 0.5 #comonly assumed to be 0.5
R = 8.314 #ideal gas constant
F = 96485.3321 # Faraday constant s A / mol
T = 293 #K room temperature

for k_s in k_s_list:
    j = k_s * np.exp(z*alpha*F*V/(R*T))
    plt.plot(V,j, label = k_s)

plt.legend()
plt.ylim([0,k_s_list[len(k_s_list)-1] * np.exp(z*alpha*F*0.2/(R*T))])
plt.show()