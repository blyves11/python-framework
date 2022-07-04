import numpy as np
from scipy import stats
import matplotlib.pylab as plt


s = np.random.normal(1,0.25,10000)
count, bins, ignored = plt.hist(s, 30, density=True)
plt.show()