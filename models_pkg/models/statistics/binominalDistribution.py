import numpy as np
from scipy.stats import binom
import matplotlib.pyplot as plt
from scipy.stats import binomtest

#chance that a test is not 0
n = 10
p = np.linspace(0,0.2)
k = 0


plt.plot(p,binom.pmf(k, n, p))
plt.show()



#test tha