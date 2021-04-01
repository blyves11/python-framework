import numpy as np
import matplotlib.pyplot as plt
import csv
from scipy.optimize import curve_fit
import auxilliaries.constants as con
from auxilliaries.plotting_library import standard_figure_settings
import pandas as pd
from sven_pkg.sven import sven_figure_settings

"""
To Do:
implement statistical evaluation

plot individual impedance: not urgent
add_data_plating: not urgent
add_data_dissolution: implement not urgent


"""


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

        self.columns = ['directory', 'label',
                        'prescan_fname', 'prescan_up_time', 'prescan_up_current', 'prescan_up_potential', #prescan
                        'prescan_down_time', 'prescan_down_current', 'prescan_down_potential', #prescan
                        'dissolution_fname', 'dissolution_time', 'dissolution_current', 'dissolution_potential', #disolution
                        'plating_fname','plating_time', 'plating_current', 'plating_potential', #plating
                        'measurment_fname', 'measurement_up_time', 'measurement_up_current', 'measurement_up_potential', # actual measurment
                        'measurement_down_time', 'measurement_down_current', 'measurement_down_potential', # actual measurment
                        'postscan_fname',  'postscan_up_time', 'postscan_up_current', 'postscan_up_potential', # postscan measurment
                        'postscan_down_time', 'postscan_down_current', 'postscan_down_potential', # postscan measurment
                        'impedance_fname', 'impedance_frequency', 'impedance_Z_real', 'impedance_Z_negimag', 'impedance_magnitude', 'impedance_negphase', 'impedance_acceptable'] #impedance measurement


        self.dataFrame = pd.DataFrame(columns = self.columns)


    def add_data_dissolution(self):
        pass

    def add_data_plating(self):
        pass

    def add_data_impedance(self, new_directory, new_fname, label, impedance_cutoff = 5e6):
        """

        adds impedance data to the dataframe

        :param new_directory: directory where the data is saved
        :type new_directory: string
        :param new_filename: name of the saved data
        :type new_filename: string
        :param label: label for the data
        :type label: string

        """
        data = np.loadtxt(new_directory + new_fname, skiprows = 1)

        impedance_frequency  = data[:,0]
        impedance_Z_real    = data[:,1]
        impedance_Z_negimag = data[:,2]
        impedance_magnitude = data[:,3]
        impedance_negphase  = data[:,4]


        #cbheck if impedance acceptable
        impedance_acceptable = impedance_magnitude[impedance_frequency == 0.1] <= impedance_cutoff

        all_data = {'directory':                    new_directory,
                    'label':                        label,
                    'impedance_fname':              new_fname,
                    'impedance_frequency':          impedance_frequency,
                    'impedance_Z_real':             impedance_Z_real,
                    'impedance_Z_negimag':          impedance_Z_negimag,
                    'impedance_magnitude':          impedance_magnitude,
                    'impedance_negphase':           impedance_negphase,
                    'impedance_acceptable':         impedance_acceptable
        }

        index = self.dataFrame[self.dataFrame['label'] == label].index

        if len(index) == 0:
            self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

        else:
            for key in all_data:

                # if key == 'label' or 'directory':
                #     continue
                # else:
                self.dataFrame[key][index[0]] = all_data[key]



    def add_data_measurement(self, new_directory, new_fname, label):
        """

        adds measurement data to the dataframe
        not clean implementation be aware that there could be problems

        :param new_directory: directory where the data is saved
        :type new_directory: string
        :param new_filename: name of the saved data
        :type new_filename: string
        :param label: label for the data
        :type label: string

        """

        data = np.loadtxt(new_directory + new_fname, skiprows = 1)

        order = np.loadtxt(new_directory + new_fname, dtype = str, delimiter = '\t')[0,:]
        pot = int(np.argwhere(order =='WE(1).Potential (V)'))
        cur = int(np.argwhere(order =='WE(1).Current (A)'))


        #seperate up and down
        potential = data[:,pot]
        current = data[:,cur]
        direction = np.empty(np.shape(potential))
        direction[0] = 1
        direction[1:] = potential[1:] - potential[:-1]
        potential_up = potential[direction>0]
        potential_down = potential[direction<0]
        current_up =   current[direction>0]
        current_down = current[direction<0]

        #measument and post scan
        potential_up_direction = np.empty(np.shape(potential_up))
        potential_up_direction[0] = 0
        potential_up_direction[1:] = potential_up[1:] - potential_up[:-1]
        index_turn = np.argwhere(potential_up_direction < 0)[0][0]

        potential_up_meas = potential_up[:index_turn]
        potential_up_post = potential_up[index_turn:]
        current_up_meas = current_up[:index_turn]
        current_up_post = current_up[index_turn:]


        potential_down_direction = np.empty(np.shape(potential_down))
        potential_down_direction[0] = 0
        potential_down_direction[1:] = potential_down[1:] - potential_down[:-1]
        index_turn = np.argwhere(potential_down_direction > 0)[0][0]
        print('index', index_turn)
        print('len', len(potential_down))

        potential_down_meas = potential_down[:index_turn]
        potential_down_post = potential_down[index_turn:]
        current_down_meas = current_down[:index_turn]
        current_down_post = current_down[index_turn:]




        all_data = {'directory':                    new_directory,
                    'label':                        label,
                    'measurment_fname':             new_fname,
                    'measurement_up_time':          [],
                    'measurement_up_current':       current_up_meas,
                    'measurement_up_potential':     potential_up_meas,
                    'measurement_down_time':        [],
                    'measurement_down_current':     current_down_meas,
                    'measurement_down_potential':   potential_down_meas,
                    'postscan_fname':               new_fname,
                    'postscan_up_time':             [],
                    'postscan_up_current':          current_up_post,
                    'postscan_up_potential':        potential_up_post,
                    'postscan_down_time':           [],
                    'postscan_down_current':        current_down_post,
                    'postscan_down_potential':      potential_down_post}



        index = self.dataFrame[self.dataFrame['label'] == label].index

        if len(index) == 0:
            self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

        else:
            for key in all_data:
                # if key == 'label' or 'directory':
                #     continue
                # else:
                self.dataFrame[key][index[0]] = all_data[key]


    def add_data_prescan(self,new_directory, new_fname, label):
        """

        adds prescan data
        not very celan implemented be aware of possible problems

        :param new_directory: directory where the data is saved
        :type new_directory: string
        :param new_filename: name of the saved data
        :type new_filename: string
        :param label: label for the data
        :type label: string

        """

        data = np.loadtxt(new_directory + new_fname, skiprows = 1)

        order = np.loadtxt(new_directory + new_fname, dtype = str, delimiter = '\t')[0,:]
        pot = int(np.argwhere(order =='WE(1).Potential (V)'))
        cur = int(np.argwhere(order =='WE(1).Current (A)'))


        #seperate up and down
        potential = data[:,pot]
        current = data[:,cur]
        direction = np.empty(np.shape(potential))
        direction[0] = 1
        direction[1:] = potential[1:] - potential[:-1]
        potential_up = potential[direction>0]
        potential_down = potential[direction<0]
        current_up =   current[direction>0]
        current_down = current[direction<0]

        all_data = {'directory':                new_directory,
                    'label':                    label,
                    'prescan_fname':            new_fname,
                    'prescan_up_time':          [],
                    'prescan_up_current':       current_up,
                    'prescan_up_potential':     potential_up,
                    'prescan_down_time':        [],
                    'prescan_down_current':     current_down,
                    'prescan_down_potential':   potential_down}



        index = self.dataFrame[self.dataFrame['label'] == label].index

        if len(index) == 0:
            self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

        else:
            for key in all_data:

                # if key == 'label' or 'directory':
                #     continue

                self.dataFrame[key][index[0]] = all_data[key]
                # print(key)
                # print(self.dataFrame[key][index[0]])







    def plot_all_measurements(self,x = 'measurement_up_current', y ='measurement_up_potential',
                              x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                              pot_region = '', save_name = ''):
        """ plots all the cv curves adn saves in the respective directory"""


        for i in range(self.dataFrame.shape[0]):
            fig = plt.figure()

            current = self.dataFrame[y].values[i]
            potential = self.dataFrame[x].values[i]


            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.plot(potential[curve_points], current[curve_points])
            plt.xlabel(x_axis_label)
            plt.ylabel(y_axis_label)
            #print(self.dataFrame['directory'].values[i] + '_' + self.dataFrame['label'].values[i] + '.png')
            fig.savefig(self.dataFrame['directory'].values[i] + save_name + '_' + self.dataFrame['label'].values[i] + '.png', format = 'png', dpi = 300)
            plt.close()


    def plot_all_measurements_impedance(self,x = 'impedance_frequency', y='impedance_magnitude',
                             x_axis_label = 'frequency [Hz]', y_axis_label = 'impedance [$\Omega$]',
                             pot_region = '', save_name = ''):
        """ plots all the impedance curves
        variables current and potentail are not really current and potential and are ther because of lazyness
        of someone who wrote the code

        """


        for i in range(self.dataFrame.shape[0]):
            fig = plt.figure()

            current = self.dataFrame[y].values[i]
            potential = self.dataFrame[x].values[i]


            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.loglog(potential[curve_points], current[curve_points])
            plt.xlabel(x_axis_label)
            plt.ylabel(y_axis_label)
            #print(self.dataFrame['directory'].values[i] + '_' + self.dataFrame['label'].values[i] + '.png')
            fig.savefig(self.dataFrame['directory'].values[i] + save_name + '_' + self.dataFrame['label'].values[i] + '.png', format = 'png', dpi = 300)
            plt.close()

    def plot_multiple_measurements(self, x = 'measurement_up_potential', y ='measurement_up_current',
                                   x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                                   pot_region = '', save_name = '', index_list = ''):
        """plots multiple curves into one plot in the first directory"""

        fig = plt.figure()

        if index_list == '':
            index_list = range(self.dataFrame.shape[0])

        for i in index_list:


            current = self.dataFrame[y].values[i]
            potential = self.dataFrame[x].values[i]
            #print(current)

            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.plot(potential[curve_points], current[curve_points], label = self.dataFrame['label'].values[i])

        plt.xlabel(x_axis_label)
        plt.ylabel(y_axis_label)
        plt.legend()

        fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
        plt.close()

    def plot_multiple_measurements_normalized(self, x = 'measurement_up_potential', y ='measurement_up_current',
                                   x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                                   pot_region = '', save_name = '', index_list = ''):
        """plots multiple curves into one plot in the first directory"""

        fig = plt.figure()

        if index_list == '':
            index_list = range(self.dataFrame.shape[0])

        for i in index_list:


            current = self.dataFrame[y].values[i] # run1: / self.dataFrame['max current'].values[i]
            potential = self.dataFrame[x].values[i]
            print(current)

            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.plot(potential[curve_points], current[curve_points], label = self.dataFrame['label'].values[i])

        plt.xlabel(x_axis_label)
        plt.ylabel(y_axis_label)
        plt.legend()

        fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
        plt.close()




    def plot_multiple_measurements_impedance(self, x ='impedance_frequency', y='impedance_magnitude',
                                   x_axis_label = 'frequency [Hz]', y_axis_label = 'impedance [$\Omega$]',
                                   pot_region = '', save_name = '', index_list = ''):
        """plots multiple curves into one plot in the first directory"""

        fig = plt.figure()

        if index_list == '':
            index_list = range(self.dataFrame.shape[0])

        for i in index_list:


            current = self.dataFrame[y].values[i]
            potential = self.dataFrame[x].values[i]
            #print(current)

            if pot_region != '':
                curve_points1 = potential>pot_region[0]
                curve_points2 = potential<pot_region[1]
                curve_points = np.all([curve_points1, curve_points2], axis = 0)

            else:
                curve_points = potential==potential


            plt.loglog(potential[curve_points], current[curve_points], label = self.dataFrame['label'].values[i])

        plt.xlabel(x_axis_label)
        plt.ylabel(y_axis_label)
        plt.legend()

        fig.savefig(self.dataFrame['directory'].values[0] + '_' + save_name + '.png', format = 'png', dpi = 300)
        plt.close()

    def substract_prescans(self, start_prescan = 0):
        """substracts the prescan from the measuremnent and adds it to the dataframe. Its not the cleanest code
        so it can fail under certain conditions

        :param start_prescan: defines the starting point of the substraction
        :type start_prescan: float
        """
        substracted_prescan_current = []
        substracted_prescan_potential = []

        for i in range(self.dataFrame.shape[0]):

            prescan_pot = self.dataFrame['prescan_up_potential'].values[i]
            prescan_curr = self.dataFrame['prescan_up_current'].values[i]
            prescan_curr =  prescan_curr[prescan_pot>=start_prescan]
            prescan_pot = prescan_pot[prescan_pot>=start_prescan]


            measurement_pot = self.dataFrame['measurement_up_potential'].values[i]
            measurement_curr = self.dataFrame['measurement_up_current'].values[i]

            measurement_min = np.min(measurement_pot)
            measurement_max = np.max(measurement_pot)

            prescan_min = np.min(prescan_pot)
            prescan_max = np.max(prescan_pot)

            min = np.max([prescan_min, measurement_min])
            max = np.min([prescan_max, measurement_max])

            prescan_curr = prescan_curr[prescan_pot>=min]
            prescan_pot = prescan_pot[prescan_pot>=min]

            prescan_curr = prescan_curr[prescan_pot<=max]
            prescan_pot = prescan_pot[prescan_pot<=max]


            measurement_curr = measurement_curr[measurement_pot>=min]
            measurement_pot = measurement_pot[measurement_pot>=min]

            measurement_curr = measurement_curr[measurement_pot<=max]
            measurement_pot = measurement_pot[measurement_pot<=max]

            len_min = np.min([len(measurement_curr), len(prescan_curr)])

            measurement_curr = measurement_curr[:len_min]
            measurement_pot = measurement_pot[:len_min]
            prescan_curr = prescan_curr[:len_min]
            prescan_pot = prescan_pot[:len_min]


            substracted_prescan_potential.append(measurement_pot)

            substracted_prescan_current.append(measurement_curr - prescan_curr)

        data_substracted_prescan = pd.DataFrame({'substracted_prescan_current': substracted_prescan_current})
        self.dataFrame = self.dataFrame.join(data_substracted_prescan)

        data_substracted_prescan = pd.DataFrame({'substracted_prescan_potential': substracted_prescan_potential})
        self.dataFrame = self.dataFrame.join(data_substracted_prescan)


    def find_max(self, cutoff = 0.4):
        """find the maximum current ant the peak potential below a potential cutoff and addds it to the dataframe"""

        max_current = []
        peak_potential = []

        for i in range(self.dataFrame.shape[0]):
            current = self.dataFrame['measurement_up_current'].values[i]
            potential = self.dataFrame['measurement_up_potential'].values[i]

            max_current.append(np.max(current[potential<cutoff]))
            peak_potential.append(potential[np.argmax(current[potential<cutoff])])


        data_max_current = pd.DataFrame({'max current': max_current})
        data_peak_potential = pd.DataFrame({'peak potential': peak_potential})

        self.dataFrame = self.dataFrame.join(data_max_current)
        self.dataFrame = self.dataFrame.join(data_peak_potential)

        return np.asarray(max_current)
        print(max_current)


    def find_charge(self):

        charge = []
        pot = 0
        cur = 1
        

        for i in range(self.dataFrame.shape[0]):
            current = self.dataFrame['measurement_up_current'].values[i]
            potential = self.dataFrame['measurement_up_potential'].values[i]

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
            charge.append(tot_charge)


        data_charge = pd.DataFrame({'charge': charge})
        self.dataFrame = self.dataFrame.join(data_charge)


        return np.asarray(data_charge)



    def find_tot_max(self):
        """find the maximum current ant the peak potential and addds it to the dataframe"""

        max_current = []
        peak_potential = []

        for i in range(self.dataFrame.shape[0]):
            current = self.dataFrame['measurement_up_current'].values[i]

            max_current.append(np.max(current))


        data_max_current = pd.DataFrame({'tot max current': max_current})

        self.dataFrame = self.dataFrame.join(data_max_current)
        return np.asarray(max_current)



if __name__ == '__main__':
    am = Autolab_Measurement()
    #directory =

    #fname = 'cell'
    fname = 'run'
    standard_figure_settings()


    #for i in range(1,31):
        #am.add_data_measurement(directory, fname + str(i) + '(3).txt', str(i))
        #am.add_data_prescan(directory, fname + str(i) + '(1).txt', str(i))
        #am.add_data_impedance(directory, fname + str(i) +'(4).txt', str(i))


    #am.plot_all_measurements(save_name= 'test0', x = 'prescan_up_potential', y='prescan_up_current')
    am.substract_prescans()
    #am.plot_all_measurements(save_name= 'test', x = 'substracted_prescan_potential', y='substracted_prescan_current')
    #am.plot_all_measurements_impedance(save_name= 'Impedance plot', x = 'impedance_frequency', y='impedance_magnitude')
    # am.plot_all_measurements(save_name= 'test')
    am.plot_multiple_measurements(x = 'measurement_up_potential', y ='measurement_up_current',
                                x_axis_label = 'potential [V]', y_axis_label = 'current [A]',
                                pot_region = '', save_name = 'Multiple Curves Plot ', index_list = '')
    am.plot_multiple_measurements_impedance(x='impedance_frequency', y='impedance_magnitude',
                                x_axis_label='frequency [Hz]', y_axis_label='impedance [\Omega]',
                                pot_region='', save_name='Multiple Impedances Plot ', index_list='')
    #am.find_charge()
    max = am.find_max(cutoff=0.4)
    print(max)
    x=list(range(1, 31))
    plt.plot(x, max)
    plt.show()
    std_dev = np.std(max)
    mean = np.mean(max)
    coeff_of_variance = std_dev/mean
    print(std_dev, mean, coeff_of_variance)
    #print(am.dataFrame)