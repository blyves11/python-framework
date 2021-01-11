import numpy as np
import matplotlib.pyplot as plt
import csv
from scipy.optimize import curve_fit
import auxilliaries.constants as con
from auxilliaries.plotting_library import standard_figure_settings
import pandas as pd



class Autolab_Measurement():
    """This class contains one or multiple autolab experiments
    It can be used to extract the data form the txt files
    Plot the data
    and analize the data
    """

    def __init__(self):
        "sets up and empty pandas dataframe where the data can be loaded"

        self.columns = ['directory', 'fname', 'time', 'current', 'potential', 'label']
        self.dataFrame = pd.DataFrame(columns = self.columns)

    def add_data(self, new_directory, new_fname, label = ''):
        """ add a directory to the directories of the class

        :param new_directory: directory where the data is saved
        :type new_directory: string
        :param new_filename: name of the saved data
        :type new_filename: string
        :param label: label for the data (empty by default)
        :type label: string

        """

        data = np.loadtxt(new_directory + new_fname, skiprows = 1)

        order = np.loadtxt(new_directory + new_fname, dtype = str, delimiter = '\t')[0,:]
        pot = int(np.argwhere(order =='WE(1).Potential (V)'))
        cur = int(np.argwhere(order =='WE(1).Current (A)'))

        all_data = {self.columns[0]: new_directory,
                self.columns[1]: new_fname,
                self.columns[2]: [],
                self.columns[3]: data[:,cur],
                self.columns[4]: data[:,pot],
                self.columns[5]: label}

        self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)



    def plot_all(self, pot_region = '', save_name = ''):
        """ plots all the cv curves adn saves in the respective directory"""


        for i in range(self.dataFrame.shape[0]):
            fig = plt.figure()

            current = self.dataFrame['current'].values[i]
            potential = self.dataFrame['potential'].values[i]
            print(current)

            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.plot(potential[curve_points], current[curve_points])
            plt.xlabel('potential [V]')
            plt.ylabel('current [A]')
            print(self.dataFrame['directory'].values[i] + '_' + self.dataFrame['label'].values[i] + '.png')
            fig.savefig(self.dataFrame['directory'].values[i] + save_name + '_' + self.dataFrame['label'].values[i] + '.png', format = 'png', dpi = 300)



    def plot_multiple_curves(self, pot_region = '', save_name = '', index_list = ''):
        """plots multiple curves into one plot in the first directory"""

        fig = plt.figure()

        if index_list == '':
            index_list = range(self.dataFrame.shape[0])

        for i in index_list:


            current = self.dataFrame['current'].values[i]
            potential = self.dataFrame['potential'].values[i]
            print(current)

            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.plot(potential[curve_points], current[curve_points], label = self.dataFrame['label'].values[i])

        plt.xlabel('potential [V]')
        plt.ylabel('current [A]')
        plt.legend()

        fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)

    def find_max(self, cutoff = 0.4):
        """find the maximum current ant the peak potential below a potential cutoff and addds it to the dataframe"""

        max_current = []
        peak_potential = []

        for i in range(self.dataFrame.shape[0]):
            current = self.dataFrame['current'].values[i]
            potential = self.dataFrame['potential'].values[i]

            max_current.append(np.max(current[potential<cutoff]))
            peak_potential.append(potential[np.argmax(current[potential<cutoff])])


        data_max_current = pd.DataFrame({'max current': max_current})
        data_peak_potential = pd.DataFrame({'peak potential': peak_potential})

        self.dataFrame = self.dataFrame.join(data_max_current)
        self.dataFrame = self.dataFrame.join(data_peak_potential)

        return np.asarray(max_current)




    def find_tot_max(self):
        """find the maximum current ant the peak potential below a potential cutoff and addds it to the dataframe"""

        max_current = []
        peak_potential = []

        for i in range(self.dataFrame.shape[0]):
            current = self.dataFrame['current'].values[i]

            max_current.append(np.max(current))


        data_max_current = pd.DataFrame({'tot max current': max_current})

        self.dataFrame = self.dataFrame.join(data_max_current)
        return np.asarray(max_current)



if __name__ == '__main__':
    am = Autolab_Measurement()
    directory = ['Z:\\alex_yves\Experiments\Stephan_Leuch\SL_14_linearityOfConcentration\SL14_Test_01\\',
                 'Z:\\alex_yves\Experiments\Stephan_Leuch\SL_14_linearityOfConcentration\SL14_Test_02\\']

    fname = ['SL14_Test_01(3).txt',
            'SL14_Test_02(3).txt']
    standard_figure_settings()

    for i in range(len(directory)):
        am.add_data(directory[i], fname[i])

    am.plot_all(pot_region=[0,0.5])
    am.plot_multiple_curves(pot_region=[0,0.5], save_name = 'test')
    am.find_max()

    print(am.dataFrame)