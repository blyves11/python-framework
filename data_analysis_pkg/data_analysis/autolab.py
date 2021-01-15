import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from auxilliaries.plotting_library import standard_figure_settings
import pandas as pd


def ffth_ord_poly(x, a, b, c, d, e, f):
    """helper function for the function find charge"""
    return (a * x) + (b * x ** 2) + (c * x ** 3) + (d * x ** 4) + (e * x ** 5) + f


def objective(x, a, b, c, d):
    """helper function for the function find charge"""
    return (a * np.exp(b * x)) + c * x + d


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
            plt.close()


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
        plt.close()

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


    def find_charge(self):

        charge = []
        pot = 0
        cur = 1
        

        for i in range(self.dataFrame.shape[0]):
            current = self.dataFrame['current'].values[i]
            potential = self.dataFrame['potential'].values[i]

            data = np.empty((len(potential),2))
            data[:,pot] = potential
            data[:,cur] = current

            data_length = len(data[:, pot])
            start_frst_sweep = np.argmin(abs(data[:int(data_length / 2), pot] + 0.1))
            start_scnd_sweep = int(data_length / 2) + np.argmin(data[int(data_length / 2):(data_length - 100), pot])
            end_scnd_sweep = start_scnd_sweep + np.argmax(data[start_scnd_sweep:, pot])

            scnd_sweep = data[start_scnd_sweep:end_scnd_sweep, :]
            scnd_sweep_length = len(scnd_sweep[:, pot])

            frst_sweep_end = np.argmax(data[:start_scnd_sweep, pot])
            frst_sweep = data[:frst_sweep_end, :]
            frst_sweep_length = len(frst_sweep[:, pot])

            fit_values = np.where((frst_sweep[:, pot] >= 0) & (frst_sweep[:, pot] <= 0.8))

            x = frst_sweep[fit_values, pot][0, :]
            y = frst_sweep[fit_values, cur][0, :]

            popt, _ = curve_fit(ffth_ord_poly, x, y)
            a, b, c, d, e, f = popt  # define a sequence of inputs between the smallest and largest known inputs
            x_peak = frst_sweep[start_frst_sweep:, pot]
            # calculate the output for the range
            y_peak = ffth_ord_poly(x_peak, a, b, c, d, e, f)

            end_of_peak = 0
            i = 100
            while i < len(y_peak) - 2:
                if (y_peak[i] < y_peak[i + 1]) & (y_peak[i] < y_peak[i - 1]):
                    end_of_peak = i
                    break
                i += 1

            fit_values_one = np.where((frst_sweep[:, pot] >= -0.4) & (frst_sweep[:, pot] <= -0.1))
            fit_values_two = np.where(
                (frst_sweep[:, pot] >= x_peak[end_of_peak] + 0.03) & (frst_sweep[:, pot] <= x_peak[end_of_peak] + 0.13))

            x = np.concatenate((frst_sweep[fit_values_one, pot][0, :], frst_sweep[fit_values_two, pot][0, :]))
            y = np.concatenate((frst_sweep[fit_values_one, cur][0, :], frst_sweep[fit_values_two, cur][0, :]))

            popt, _ = curve_fit(objective, x, y, maxfev=50000)
            a, b, c, d = popt  # define a sequence of inputs between the smallest and largest known inputs
            x_line = frst_sweep[:, pot]
            # calculate the output for the range
            y_line = objective(x_line, a, b, c, d)

            interval_duration = 0.01  # 100 Hz measurement -> 0.01sec per value
            tot_charge = interval_duration * sum(frst_sweep[start_frst_sweep:start_frst_sweep + end_of_peak + 50, cur] - y_line[
                                                                                                                          start_frst_sweep:start_frst_sweep + end_of_peak + 50])

            print(tot_charge)

            charge.append(tot_charge)


        data_charge = pd.DataFrame({'charge': charge})
        self.dataFrame = self.dataFrame.join(data_charge)


        return np.asarray(data_charge)



def find_tot_max(self):
        """find the maximum current ant the peak potential and addds it to the dataframe"""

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
    directory = [r'X:\alex_yves\Experiments\Stephan_Leuch\SL14_linearityOfConcentration\SL14_Test_13\\',
                 r'X:\alex_yves\Experiments\Stephan_Leuch\SL14_linearityOfConcentration\SL14_Test_14\\',
                 r'X:\alex_yves\Experiments\Stephan_Leuch\SL14_linearityOfConcentration\SL14_Test_15\\',
                 r'X:\alex_yves\Experiments\Stephan_Leuch\SL14_linearityOfConcentration\SL14_Test_16\\',
                 r'X:\alex_yves\Experiments\Stephan_Leuch\SL14_linearityOfConcentration\SL14_Test_17\\']

    fname = ['SL14_Test_13(3).txt',
            'SL14_Test_14(3).txt',
            'SL14_Test_15(3).txt',
            'SL14_Test_16(3).txt',
            'SL14_Test_17(3).txt']
    standard_figure_settings()

    for i in range(len(directory)):
        am.add_data(directory[i], fname[i], label = str(i))

#    am.plot_all(pot_region=[0,0.5])
#    am.plot_multiple_curves(pot_region=[0,0.5], save_name = 'test')
    am.find_charge()

    print(am.dataFrame)