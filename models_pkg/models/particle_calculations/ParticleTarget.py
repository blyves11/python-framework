import numpy as np
import matplotlib.pylab as plt

def concentration_RT(T_0,R,K):

    return (T_0+R+K-np.sqrt((T_0+R+K)**2-4*(R*T_0)))/2


T_0 = np.linspace(0,2.72e-8,1000)
R =(8e-12 * 10)
K_list = [1e-7]

for K in K_list:
    plt.plot(T_0,concentration_RT(T_0,R,K))

plt.show()
