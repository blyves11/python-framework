from sven_pkg.sven import sven_figure_settings as sv
import numpy as np
import matplotlib.pylab as plt

sv.sven_figure_settings(markersize=2)
x = [2.2,3.2,4.23,5.34,6.31]
x_labels = ["Unbuffered",3,4,5,6]
y_values = np.array([(18.08,32.5,52.8),(16,19.53,16.95),(7.14,4.72,8.12),(3.36,0.986,3.57),(0.77,0.389,0.387)])
y = y_values*10e-7
print(y)
plt.scatter(x,y[:,0])
plt.scatter(x,y[:,1])
plt.scatter(x,y[:,2])
plt.xticks(x,x_labels)
plt.xlabel('pH')
plt.ylabel('Peak Charges [C]')
plt.show()