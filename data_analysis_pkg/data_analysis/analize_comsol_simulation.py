import numpy as np
import matplotlib.pylab as plt

class ComsolSimulation():
    def __init__(self,directory):
        self.directory = directory
        self.XI, self.YI, self.timeI, self.cI     = self.read_I_minus_concentration('I')
        self.XI2, self.Y_I2, self.timeI2, self.cI2    = self.read_I_minus_concentration('I2')
        self.XI3, self.YI3, self.timeI3, self.cI3    = self.read_I_minus_concentration('I3')


    def interporlate(self,X,Y,Z):
        c = interp2d(X,Y,Z)
        return c



    def read_I_minus_concentration(self,fname):

        data    = np.loadtxt(self.directory + fname + '_concentration.txt', skiprows = 9)
        data_t  = np.loadtxt(self.directory + fname + '_concentration.txt', skiprows = 8, dtype = str, delimiter= '\t')

        x_list = data[:,0]
        y_list = data[:,1]

        c_all_tinmes_lists = data[:, 2:] * 1e-3



        number_of_timepoints = np.shape(data)[1]-2
        revearsed_header = data_t[0][::-1]

        revearsed_endtime = revearsed_header.split('=')[0]
        endtime = float(revearsed_endtime[::-1])

        time = np.linspace(0, endtime, number_of_timepoints)

        N = int(np.shape(c_all_tinmes_lists)[0]**0.5)

        X = x_list.reshape(N,N)
        Y = y_list.reshape(N,N)

        concentration = []
        for i in range(len(time)):

            concentration.append(c_all_tinmes_lists[:,i].reshape(N,N))

        return X,Y,time,concentration




if __name__ == '__main__':

    directory = 'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB002 (Simulation of iodine reactions and diffusion)\Current setup no pulse\Including Nerst equation\\'

    c = ComsolSimulation(directory)
    for i in range(25):
        plt.subplot(5,5,i+1)
        plt.contourf(c.XI, c.YI, c.cI2[i],20)
        plt.colorbar()
    plt.show()



