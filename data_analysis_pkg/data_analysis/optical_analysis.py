import matplotlib.pylab as plt
import numpy as np
from scipy.optimize import curve_fit


def line(x,a,b):
    return a*x + b


def moving_average(a, n=3) :
    ret = np.cumsum(a, dtype=float)
    ret[n:] = ret[n:] - ret[:-n]
    return ret[n - 1:] / n



def analysis(filenames, c_list, l_list,smoothing = 'True'):

    intensity_list = []
    signal = []
    i = -1
    fig =  plt.figure()
    crop_x = 10000
    for filename in filenames:
        i = i+1
        data = np.loadtxt(filename+ '.csv',skiprows = 1, delimiter=',')

        pixels = data[:,0]#/119*4
        intensity = data[:,1]

        potp, conv = curve_fit(line,pixels,intensity)


        if smoothing:
            intensity = moving_average(intensity,n=10)# smoothing
            pixels = moving_average(pixels,n=10) # smoothing

        intensity = intensity - (line(pixels, potp[0], potp[1]))
        intensity = intensity - np.max(intensity)

        if np.max(pixels) < crop_x:
            crop_x = np.max(pixels)

        signal.append(-1*np.min(intensity))
        intensity_list.append(intensity)
        #if filename == '1_1' or filename == '1_2' or filename == '1_3' or filename == '0_1' or filename == '0_2' or filename == '0_3':
        plt.plot(pixels,intensity,color = c_list[len(c_list)-1-i], label = l_list[i])

    plt.legend()
    plt.ylabel('intensity [a.u.]')
    plt.xlabel('length [mm]')
    #plt.xlim([2.5,6])
    plt.xlim([0,crop_x])
    #fig.savefig('optical raw data SI' + '.png', format = 'png', dpi = 1200)
    plt.legend()
    fig.savefig('optical raw data' + '.png', format = 'png', dpi = 300)

    return signal