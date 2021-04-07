from auxilliaries.plotting_library import figure_set_business
import numpy as np
import matplotlib.pylab as plt

figure_set_business(markersize=1, colorsetlength="m")  # "s", "m", "l" or "xl" for color set length


x = np.linspace(0,1,100)
for i in range(6):
    y=x**2 *i

    plt.plot(x,y, label="test")
    plt.legend()
plt.savefig('testfig.pdf')
plt.savefig('testfig.png')
plt.show()
