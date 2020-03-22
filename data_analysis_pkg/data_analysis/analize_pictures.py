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


def analize_fiji_area(directory,fname, axis):
    zero = []
    average = []
    standardev = []
    max = 0
    for i in range(len(directory)):
        data = np.loadtxt(directory[i] + fname[i], skiprows=1, delimiter=',')
        maximum = np.max(data[:,3])
        if maximum > max:
            max = maximum

    print(max)



    for i in range(len(directory)):

        data = np.loadtxt(directory[i] + fname[i],skiprows = 1,delimiter = ',')
        if fname[i][0]  != '0':
            N = int(np.shape(data)[0])
            Ny = np.where(data[:,1] - data[0,1] ==0)[0][1]
            Nx = int(N/Ny)





            X = data[:, 1].reshape(Nx, Ny)
            Y = data[:, 2].reshape(Nx, Ny)
            Z = data[:, 3].reshape(Nx, Ny)

            min = []

            for i in range(np.shape(Z)[1]):
                min.append(max - np.min(Z[:,i]))


            min = np.asarray(min)

            average.append(np.mean(min))
            standardev.append(np.std(min))

        else:
            zero.append(np.mean(max-data[:,3]))

    average.append(np.mean(zero))
    standardev.append(np.std(zero))

    print(average)
    print(standardev)

    fig = plt.figure()
    plt.errorbar(x_axis,average, yerr = standardev)
    fig.savefig(directory[0] + 'comparison' + '_' + str(len(directory)) + '.png', dpi=600, format='png')





if __name__ == '__main__':

    from auxilliaries.plotting_library import standard_figure_settings
    standard_figure_settings()


    directory =['T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\',
                'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB004 (Low concentration optimization)\pictures of strips\\'
                ]

    fname = ['1x.csv',
             '2x.csv',
             '5x.csv',
             '10x.csv',
             '20x.csv',
             '0x.csv',
             '0x2.csv',
             '0x3.csv',
             '0x4.csv',
             '0x5.csv',]

    OD_1 = 3.58e12/50 * 1e3 * 5e-6

    x_axis = [OD_1,OD_1/2,OD_1/5,OD_1/10,OD_1/20,0]
    # analize_fiji_proflies(direcotry,fname, x_axis)

    analize_fiji_area(directory,fname,x_axis)


