from sven_pkg.sven import sven_figure_settings as sv
from data_analysis.autolab2 import Autolab_Measurement
import numpy as np
import matplotlib.pylab as plt
import pandas

sv.sven_figure_settings(markersize=2)
x = [3.2,4.23,5.34,6.31,7.26]
y_values = np.array([(40.2,35.3,62),(22.4,40.6,61.3),(8.5,7.2,28.8),(4,2.7,5.3),(3.1,1.9,5.28)])
y = y_values*10e-6
print(y)
plt.scatter(x,y[:,0])
plt.scatter(x,y[:,1])
plt.scatter(x,y[:,2])
plt.xlabel('pH')
plt.ylabel('Peak Current [A]')
plt.show()