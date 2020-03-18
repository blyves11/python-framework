import numpy as np
import matplotlib.pylab as plt

from scipy.optimize import curve_fit


def analize_fiji_proflies(directroy,fname,x_axis):
    min = []
    for i in range(len(directroy)):

        data = np.loadtxt(directroy[i] + fname[i],skiprows = 1)
        min.append(np.min(data[:,1]))


    plt.plot(x_axis, min,'-o')
    plt.show()

if __name__ == '__main__':
    direcotry =['T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\']

    fname = ['1x_g1.xls',
             '2x_g1.xls',
             '5x_g1.xls',
             '10x_g1.xls',
             '20x_g1.xls']

    x_axis = [1,1/2,1/5,1/10,1/20]
    analize_fiji_proflies(direcotry,fname, x_axis)

