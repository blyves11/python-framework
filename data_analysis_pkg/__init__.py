import numpy as np
import matplotlib.pylab as plt
import matplotlib.cm as cm
from matplotlib.colors import LogNorm

class Comsol_Simulation():

    def __init__(self, directory):

        self.directory = directory
        self.X_I, self.Y_I, self.t_I, self.Concentration_I = self.read_concentration('I')
        self.X_I2, self.Y_I2, self.t_I2, self.Concentration_I2 = self.read_concentration('I2')
        self.X_I3, self.Y_I3, self.t_I3, self.Concentration_I3 = self.read_concentration('I3')


    def read_concentration(self, species):

        """returns:
        X: meshgrid of x values
        Y: meshgrid of y vlues
        time: list of the times
        concentration: list of meshgrids of the concentrtion for each time point
        """""

        fname = species + '_concentration.txt'

        #data of position and concentration
        data = np.loadtxt(self.directory + fname ,skiprows =9)

        #read the time out of the header
        data_t = np.loadtxt(self.directory + fname ,skiprows =8, dtype = str, delimiter='\t')
        reversed_header = data_t[0][::-1]
        reversed_last_time = reversed_header.partition('=')[0]
        last_time = float(reversed_last_time[::-1])

        time = np.linspace(0,last_time, np.shape(data)[1]-2)



        #array of concentration (1d for each time)
        concentration = data[:, 2:]

        #list of x and y values
        x = data[:,0]
        y = data[:,1]

        #make a meshgrid out of the list
        N = int(np.shape(concentration)[0]**.5)
        X = x.reshape(N, N)
        Y = y.reshape(N, N)

        #make a list of meshgrids of the concentration
        Concentration = []
        for i in range(len(time)):
            Concentration.append(concentration[:,i].reshape(N,N))

        return X,Y,time,Concentration






if __name__ == '__main__':
    directory = 'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB002 (Simulation of iodine reactions and diffusion)\Current setup no pulse\Including Nerst equation\\'
    simuI = Comsol_Simulation(directory)
    directory = 'T:\\alex_yves\Experiments\Yves Blickenstorfer\YB002 (Simulation of iodine reactions and diffusion)\Current setup no pulse\Including Nerst equation\\'
    simuI3 = Comsol_Simulation(directory)

    print(np.max(simuI.Concentration_I3[6]-simuI3.Concentration_I3[6]))
    # plt.plot(np.max(simuI.Concentration_I3[6]-simuI3.Concentration_I3[6]))
    #
    # plt.colorbar()
    # plt.show()

