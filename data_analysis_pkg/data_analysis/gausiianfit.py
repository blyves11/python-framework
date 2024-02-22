import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit


x = np.linspace(-0.2,0.2)
a = 1e-6
b = 5
c = 1e-6
m = 1e-6

y = a * np.exp(b * x) +m*x +c

plt.plot(x,y)
plt.show()