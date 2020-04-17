import numpy as np
import matplotlib.pyplot as plt
import csv
from scipy.optimize import curve_fit




class Bipot_Measurement():

    """most likely current 22 should be substracted from current 1"""
    def __init__(self, directory, fname):
        self.directory = directory
        self.fname = fname

        self.load_data()

    def load_data(self):

        self.data = np.loadtxt(self.directory + self.fname + '.tsv', delimiter= '\t', dtype = str)

        for i in range(np.shape(self.data)[0]):
            for j in range(np.shape(self.data)[1]):

                self.data[i,j] = self.data[i,j].replace(',','.')
                self.data[i,j] = self.data[i,j].replace('E','e')

                if self.data[i,j] == '':
                    self.data[i,j] = '0'


        self.data =self.data.astype(float)
        wtf =           self.data[0]
        self.pot1 =          self.data[1]
        self.pot2 =          self.data[2]
        self.curr1 =         self.data[3]
        self.curr2 =         self.data[4]
        self.curr3 =         self.data[5]
        self.line_number =   self.data[6]
        self.dt =            self.data[7]

        self.P_WE1 = self.pot1 + self.pot2
        self.P_WE2 = self.pot2




if __name__ == '__main__':
    directory = 'C:\\Users\\blyve\Documents\PHD\Potentiostat\Data\Strip 21\\'
    fname1 = 'Strip 21'
    fname2 = 'Strip 21 cycle 2'
    sig = Bipot_Measurement(directory,fname1)
    back = Bipot_Measurement(directory,fname2)

    P_WE1_cv = sig.P_WE1[sig.P_WE1>-0.4]

    c1_cv    = sig.curr1[sig.P_WE1>-0.4]
    c2_cv    = sig.curr2[sig.P_WE1>-0.4]
    c3_cv    = sig.curr3[sig.P_WE1>-0.4]


    P_WE1_cv_b = back.P_WE1[back.P_WE1>-0.4]

    c1_cv_b    = back.curr1[back.P_WE1>-0.4]
    c2_cv_b    = back.curr2[back.P_WE1>-0.4]
    c3_cv_b    = back.curr3[back.P_WE1>-0.4]

    plt.subplot(3,1,1)
    plt.plot(P_WE1_cv,c1_cv)
    plt.plot(P_WE1_cv_b,c1_cv_b)
    plt.subplot(3,1,2)
    plt.plot(P_WE1_cv,c2_cv)
    plt.plot(P_WE1_cv_b,c2_cv_b)
    plt.subplot(3,1,3)
    plt.plot(P_WE1_cv,c3_cv)
    plt.plot(P_WE1_cv_b,c3_cv_b)
    plt.show()


print('finished')