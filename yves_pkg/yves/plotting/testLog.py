import numpy as np
import matplotlib.pylab as plt

x = np.logspace(-5,7)
y = 2*x+10



plt.loglog(x,y)
plt.show()