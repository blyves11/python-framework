from auxilliaries.plotting_library import standard_figure_settings
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import numpy as np

def f(x,a):
    return a*x**(1/2)

standard_figure_settings()
x = [0.05, 0.1, 0.1, 0.2, 0.3, 0.3, 0.5]
y = [0.38, 0.38, 0.45, 0.46, 0.7, 0.9, 0.78]

popt, conv = curve_fit(f,x,y)
x_2 = np.linspace(min(x),max(x),100)
plt.plot(x_2, f(x_2, popt[0]))

plt.semilogx(x,y)
plt.show()

