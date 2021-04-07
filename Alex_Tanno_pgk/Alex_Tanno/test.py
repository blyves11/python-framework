from auxilliaries.plotting_library import standard_figure_settings_no_lines
import numpy as np
import matplotlib.pylab as plt

standard_figure_settings_no_lines(markersize=5)

x = np.linspace(0,1,100)
for i in range(4):
    y=x**2 *i



    plt.plot(x,y)
plt.show()