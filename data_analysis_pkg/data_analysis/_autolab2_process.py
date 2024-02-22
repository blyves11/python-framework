import sys
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from .objectives import f1, f2, f3, f12, f23, f123, objective, exp_only, gauss
from scipy.signal import find_peaks
from sklearn.preprocessing import StandardScaler


# =============================================================================
# Processing functions
# =============================================================================
def integrated_signal(self, potential1, potential2, x ="measurement_up_potential", y="measurement_up_current"):

    integral = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]


        intrest_current = current[potential > potential1]
        interest_potential = potential[potential > potential1]
        intrest_current = intrest_current[interest_potential < potential2]
        integral.append(sum(intrest_current))

    data_integral = pd.DataFrame({'integrated_signal'+y: integral})
    self.dataFrame = self.dataFrame.join(data_integral)

    return integral


def integrated_signal_absolute(self, potential1, potential2, x ="measurement_up_potential", y="measurement_up_current"):

    integral = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]


        intrest_current = current[potential > potential1]
        interest_potential = potential[potential > potential1]
        intrest_current = intrest_current[interest_potential < potential2]
        integral.append(sum(abs(intrest_current)))

    data_integral = pd.DataFrame({'integrated_signal'+y: integral})
    self.dataFrame = self.dataFrame.join(data_integral)

    return integral


def integrated_normalized_signal(self, potential1, potential2):
    integral = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame['measurement_up_current'].values[i]
        potential = self.dataFrame['measurement_up_potential'].values[i]

        # normalize
        current = (current / current[0])

        interest_current = current[potential > potential1]
        interest_potential = potential[potential > potential1]
        interest_current = interest_current[interest_potential < potential2]
        integral.append(sum(interest_current))

    data_integral = pd.DataFrame({'integrated_signal': integral})
    self.dataFrame = self.dataFrame.join(data_integral)

    return integral






def substract_reference(self, end_reference=0.5, normalized = ''):
    """substracts the reference from the measuremnent and adds it to the dataframe. Its not the cleanest code
        so it can fail under certain conditions

        :param start_reference: defines the end point of the substraction
        :type start_reference: float
        """
    substracted_reference_current = []
    substracted_reference_potential = []

    for i in range(self.dataFrame.shape[0]):
        reference_pot = self.dataFrame['reference_measurement_up_potential'].values[i]
        reference_curr = self.dataFrame[normalized + 'reference_measurement_up_current'].values[i]
        reference_curr = reference_curr[reference_pot <= end_reference]
        reference_pot = reference_pot[reference_pot <= end_reference]

        measurement_pot = self.dataFrame['measurement_up_potential'].values[i]
        measurement_curr = self.dataFrame[normalized + 'measurement_up_current'].values[i]

        measurement_min = np.min(measurement_pot)
        measurement_max = np.max(measurement_pot)

        reference_min = np.min(reference_pot)
        reference_max = np.max(reference_pot)

        min = np.max([reference_min, measurement_min])
        max = np.min([reference_max, measurement_max])

        reference_curr = reference_curr[reference_pot >= min]
        reference_pot = reference_pot[reference_pot >= min]

        reference_curr = reference_curr[reference_pot <= max]
        reference_pot = reference_pot[reference_pot <= max]

        measurement_curr = measurement_curr[measurement_pot >= min]
        measurement_pot = measurement_pot[measurement_pot >= min]

        measurement_curr = measurement_curr[measurement_pot <= max]
        measurement_pot = measurement_pot[measurement_pot <= max]

        len_min = np.min([len(measurement_curr), len(reference_curr)])

        measurement_curr = measurement_curr[:len_min]
        measurement_pot = measurement_pot[:len_min]
        reference_curr = reference_curr[:len_min]
        reference_pot = reference_pot[:len_min]

        substracted_reference_potential.append(measurement_pot)

        substracted_reference_current.append(measurement_curr - reference_curr)

    data_substracted_reference = pd.DataFrame({normalized + 'substracted_reference_current': substracted_reference_current})
    self.dataFrame = self.dataFrame.join(data_substracted_reference)

    data_substracted_reference = pd.DataFrame({normalized +'substracted_reference_potential': substracted_reference_potential})
    self.dataFrame = self.dataFrame.join(data_substracted_reference)



def substract_prescans(self, start_prescan=0):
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
        prescan_curr = prescan_curr[prescan_pot >= start_prescan]
        prescan_pot = prescan_pot[prescan_pot >= start_prescan]

        measurement_pot = self.dataFrame['measurement_up_potential'].values[i]
        measurement_curr = self.dataFrame['measurement_up_current'].values[i]

        measurement_min = np.min(measurement_pot)
        measurement_max = np.max(measurement_pot)

        prescan_min = np.min(prescan_pot)
        prescan_max = np.max(prescan_pot)

        min = np.max([prescan_min, measurement_min])
        max = np.min([prescan_max, measurement_max])

        prescan_curr = prescan_curr[prescan_pot >= min]
        prescan_pot = prescan_pot[prescan_pot >= min]

        prescan_curr = prescan_curr[prescan_pot <= max]
        prescan_pot = prescan_pot[prescan_pot <= max]

        measurement_curr = measurement_curr[measurement_pot >= min]
        measurement_pot = measurement_pot[measurement_pot >= min]

        measurement_curr = measurement_curr[measurement_pot <= max]
        measurement_pot = measurement_pot[measurement_pot <= max]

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

def save_raw_data(self, csv_name = 'data.csv', columns=None, header=None):
    """
    method to save desired columns (with desired header names) from the dataframe into a csv file
    :param self:
    :param columns: columns to extract
    :param header: (optional) new header names for extracted columns, order matters
    :return:
    """
    if columns == None:
        columns = ['label', 'measurement_up_current_current_max', 'integrated_norm_signal', 'weighted_signal',
                   'condition']

    if header == None:
        self.dataFrame.to_csv(self.dataFrame['directory'].values[0] + csv_name, columns=columns)
    else:
        self.dataFrame.to_csv(self.dataFrame['directory'].values[0] + csv_name, columns=columns, header=header)

def data_processing(self, window_size=15, cutoff=0.3, r=0.1, lower_pot = -0.4, interval_time = 0.0244):
    """
    Preprocesses data by calling smoothen_data, adjust_for_local_min, and normalize, sequentially.
    Then computes the anodic, cathodic, and weighted signal for all data.
    Note that all non-peak values are set to zero.
    The mean, median, std, and CV for anodic, cathodic, and weighted signal are summarized by condition
    :param self:
    :param window_size: window size for smoothen_data function
    :param cutoff: cutoff potential for finding anodic peak
    :param r: weight factor when computing weighted signal, r is the weight of the cathodic signal
    :param lower_pot: lower potential boundary when integrating for cathodic signal
    :param interval_time: interval time constant to take into account autolab protocol, to be adjusted if parameters of CV scan are changed.
    :return:
    """
    # preprocessing data
    self.smoothen_data('measurement_up_current', window_size=window_size)
    self.adjust_for_local_min(cutoff=cutoff)
    self.normalize('measurement_up_current')

    # computing anodic and cathodic signals
    self.find_peak_general(cutoff=cutoff)
    self.cathodic_signal(lower_pot=lower_pot, interval_time=interval_time)
    df = self.dataFrame

    # if no peaks or negative peaks, set to 0 and overwrite dataframe
    self.dataFrame.measurement_up_current_current_max = df["measurement_up_current_current_max"].apply(lambda x: 0 if x <= 0 else x)

    # compute weighted signal
    df = self.dataFrame
    all_peak_list = np.array(df[["measurement_up_current_current_max"]]).squeeze()
    all_integral_list = np.array(df[["integrated_norm_signal"]]).squeeze()

    if np.max(all_peak_list) == 0:
        combined_list = r * np.divide(all_integral_list, np.max(all_integral_list))
    else:
        combined_list = r * np.divide(all_integral_list, np.max(all_integral_list)) + \
                        (1 - r) * np.divide(all_peak_list,np.max(all_peak_list))

    # print(combined_list)
    data_weighted = pd.DataFrame({'weighted_signal': combined_list})
    self.dataFrame = self.dataFrame.join(data_weighted)
    self.dataFrame = self.dataFrame.reindex(columns=[*self.dataFrame.columns.tolist(),'anodic_mean', 'anodic_std','cathodic_mean','cathodic_std','weighted_mean', 'weighted_std'])

    # recopy new dataframe
    df = self.dataFrame
    if self.dataFrame.legend_label[0] == '':
        label_buffer = 'condition'
    else:
        label_buffer = 'legend_label'

    conditions = df[label_buffer].unique()
    # prints summary of processed/analyzed data
    print(f'Data analysis summary\n')
    print('_' * 50)
    for cond in conditions:

        peak_list = np.array(df[df[label_buffer] == cond][["measurement_up_current_current_max"]])
        anodic_mean = np.mean(peak_list)
        anodic_std = np.std(peak_list)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'anodic_mean'] = anodic_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'anodic_std'] = anodic_std
        print(f'Data for condition: {cond}\n')
        num_peak = int((peak_list>0).sum())
        print(f'Anodic signal:')
        print(f'There are {num_peak} peaks')
        print(f'Mean: {anodic_mean:.2e}')
        print(f'Median: {np.median(peak_list):.2e}')
        print(f'Standard Deviation: {anodic_std:.2e}')
        if np.mean(peak_list) == 0:
            print(f'CV cannot be computed because mean is zero\n')
        else:
            print(f'CV: {anodic_std / anodic_mean * 100:.1f}%\n')

        integral_list = np.array(df[df[label_buffer] == cond][["integrated_norm_signal"]])
        cathodic_mean = np.mean(integral_list)
        cathodic_std = np.std(integral_list)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_mean'] = cathodic_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_std'] = cathodic_std
        print(f'Cathodic signal (integrated from {lower_pot}V):')
        print(f'Mean: {cathodic_mean:.2e}')
        print(f'Median: {np.median(integral_list):.2e}')
        print(f'Standard Deviation: {cathodic_std:.2e}')
        print(f'CV: {cathodic_std / cathodic_mean * 100:.1f}%\n')

        weighted_list = np.array(df[df[label_buffer] == cond][["weighted_signal"]])
        weighted_mean = np.mean(weighted_list)
        weighted_std = np.std(weighted_list)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'weighted_mean'] = weighted_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'weighted_std'] = weighted_std
        print(f'Weighted signal:')
        print(f'Mean: {weighted_mean:.2e}')
        print(f'Median: {np.median(weighted_list):.2e}')
        print(f'Standard Deviation: {weighted_std:.2e}')
        print(f'CV: {weighted_std / weighted_mean * 100:.1f}%')
        print(u'_' * 50)



def cathodic_signal(self, lower_pot = -0.4, interval_time = 0.0244):
    """
    Integrates the normalized cathodic signal from lower pot to where the current crosses zero
    adjust_for_local_min must be called before calling this function,
    thus in the absence of an anodic peak, current reaches zero at V=0
    Also adds an 'integrated_norm_signal' column in the dataframe with the corresponding values
    :param self:
    :param lower_pot: default set to -0.4V, can be adjusted if desired
    :param interval_time: fixed to 0.0244 unless Autolab protocol is changed
    :return:
    """
    integral = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame['normalized_measurement_up_current'].values[i]
        potential = self.dataFrame['measurement_up_potential'].values[i]

        signal = current[(potential > lower_pot) & (current > 0)].sum() * interval_time
        integral.append(signal)

    data_integral = pd.DataFrame({'integrated_norm_signal': integral})
    self.dataFrame = self.dataFrame.join(data_integral)
    # print(self.dataFrame.integrated_norm_signal)
    return integral



def find_max(self, cutoff=0.5, lower_cutoff = -0.2,x = 'measurement_up_potential' , y = 'measurement_up_current'):
    """find the maximum current and the peak potential below a potential cutoff and addds it to the dataframe"""

    max_current = []
    peak_potential = []

    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]
        # print(potential[np.argmax(current[potential < cutoff])],', ', np.max(current[potential < cutoff]))
        current = current[potential > lower_cutoff]
        potential = potential[potential > lower_cutoff]

        max_current.append(np.max(current[potential < cutoff]))
        peak_potential.append(potential[np.argmax(current[potential < cutoff])])


    data_max_current = pd.DataFrame({y+'_max_current': max_current})
    data_peak_potential = pd.DataFrame({x+'_peak_potential': peak_potential})
    # print("peak potential",data_peak_potential )
    # print("max current",data_max_current )
    self.dataFrame = self.dataFrame.join(data_max_current)
    self.dataFrame = self.dataFrame.join(data_peak_potential)

    return np.asarray(max_current)


def find_peak_shift(self, data='prescan_only_lower', threshold=-0.0001, cutoff=''):
    """
    Determines the peak shift at negative voltages where we cannot scan down far enough to see the whole peak
    :param data: string, determines whether the peak should be searched in the prescan or the measurement (final CV scan)
    :param threshold: the current value which determines the location of the peak
    :param cutoff: to determine a cutoff potential value below which the peak shift should be searched
    :return: the values of the x-axis at the location where the y-axis values cross the specified threshold
    :return: an empty list if the data string was not a valid option ('prescan_only_lower', 'prescan_only_upper',
    'prescan_normal' or 'cv_scan')
    """
    if data == 'prescan_only_lower':
        x = 'measurement_down_potential'
        y = 'measurement_down_current'
    elif data == 'prescan_only_upper':
        x = 'measurement_up_potential'
        y = 'measurement_up_current'
    elif data == 'prescan_normal':
        x = 'prescan_up_potential'
        y = 'prescan_up_current'
    elif data == 'cv_scan':
        x = 'measurement_up_potential'
        y = 'measurement_up_current'
    else:
        print('Requested data not available.')
        return []

    peak_current = []
    peak_potential = []

    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        potential = self.dataFrame[x].values[i]
        if cutoff != '':
            ind_cutoff = np.argwhere(potential < cutoff)
            current = current[np.squeeze(ind_cutoff)]
            potential = potential[np.squeeze(ind_cutoff)]
        ind = np.argwhere(current < threshold)
        if data == 'prescan_only_lower':
            peak_potential.append(potential[ind[0]])
            peak_current.append(current[ind[0]])
        else:
            peak_potential.append(potential[ind[-1]])
            peak_current.append(current[ind[-1]])

    return np.squeeze(np.asarray(peak_potential))


def smoothen_data(self, column_name, window_size=15):
    """
    Smoothen data. By now this is just rolling over the data and averaging each value by the surrounding x values.
    Iterates over full dataFrame.

    Parameters
    ----------
    column_name : string
        column which will be smoothen.
    window_size : int, optional
        defines the averaging window for each value. The default is 15.

    Returns
    -------
    None.

    """

    for idx, stest in self.dataFrame.iterrows():

        data = pd.Series(stest[column_name])
        data_smoothen = data.rolling(window=window_size, min_periods=1, center=True).mean().values
        # be sure we do not lost any value. Since it must still match up with the other columns.
        if len(data) == len(data_smoothen):
            self.dataFrame[column_name][idx] = data_smoothen

def find_derivative(self, cutoff=0.8, non_peak_value=0, x = 'measurement_up_potential', y = 'measurement_up_current'):

    """
   shifts the measurement so all are around 0
   It finds the min and sets it to 0
   if it does not find a minimum the value at non_peak_value is used



   :param self:
   :return:1
   """
    """
   shifts the measurement so all are around 0
   It finds the min and sets it to 0
   if it does not find a minimum the value at non_peak_value is used



   :param self:
   :return:1
   """





    current_diff_list = []
    potential_list = []
    for i in range(self.dataFrame.shape[0]):

        current = self.dataFrame.loc[i, y]
        potential = self.dataFrame.loc[i, x]

        current = np.diff(current)
        potential = potential[:-1]

        current_diff_list.append(current)
        potential_list.append(potential)

    # self.dataFrame[y] = current_diff_list
    # self.dataFrame[x] = potential_list
    data_current_diff= pd.DataFrame({'current_diff_'+y: current_diff_list})
    self.dataFrame = self.dataFrame.join(data_current_diff)


def adjust_for_local_min(self, cutoff=0.8, non_peak_value=0, x = 'measurement_up_potential', y = 'measurement_up_current'):
    """
    shifts the measurement so all are around 0
    It finds the min and sets it to 0
    if it does not find a minimum the value at non_peak_value is used



    :param self:
    :return:1
    """

    self.find_peak_general(cutoff=cutoff, x = x, y = y)

    for i in range(self.dataFrame.shape[0]):

        current = self.dataFrame.loc[i, y]
        potential = self.dataFrame.loc[i, x]
        min = self.dataFrame.loc[i, y+'_current_min_pp']

        if min == -1:
            current_corr = current - current[np.argmin(abs(potential - non_peak_value))]
        else:
            current_corr = current - min

        self.dataFrame[y][i] = current_corr



def find_peak_derivative(self, cutoff=[-0.2,0.3], x = 'measurement_up_potential', y = 'current_diff_measurement_up_current'):



    for idx, stest in self.dataFrame.iterrows():
        current = stest[y]
        potential = stest[x][:-1]

        real_current = stest['measurement_up_current'][:-1]


        pot_dif = potential[1]-potential[0]

        current_analized = current[potential< cutoff[1]]
        real_current = real_current[potential< cutoff[1]]
        potential_analized = potential[potential< cutoff[1]]

        current_analized  = current_analized [potential_analized > cutoff[0]]
        real_current = real_current[potential_analized > cutoff[0]]
        potential_analized = potential_analized [potential_analized >cutoff[0]]

        peaks, _ = find_peaks(current_analized, distance = 0.3//pot_dif, width = 0.03//pot_dif)
        if peaks == 'none':
            self.dataFrame.loc[idx,'current_diff_'+ y+'_current_max'] = current_analized[peaks]
            self.dataFrame.loc[idx,'current_diff_'+ x+'_current_max'] = potential_analized[peaks]
        else:
            self.dataFrame.loc[idx,'current_diff_'+ y+'_current_max'] = 'none'
            self.dataFrame.loc[idx,'current_diff_'+ x+'_current_max'] = 'none'

        # plt.plot(potential_analized,real_current)
        # plt.plot(potential_analized[peaks],real_current[peaks])
        # plt.legend()
        # plt.show()



    return


def find_peak_substracted(self,cutoff=[-0.1,0.3], non_peak_value = 0,x = 'measurement_up_potential', y ='linSubstract_measurement_up_current'):


    current_peak_list = []

    for idx, stest in self.dataFrame.iterrows():
        current = stest[y]
        potential = stest[x]

        real_current = stest['measurement_up_current']


        pot_dif = potential[1]-potential[0]

        current_analized = current[potential< cutoff[1]]
        real_current = real_current[potential< cutoff[1]]
        potential_analized = potential[potential< cutoff[1]]

        current_analized  = current_analized [potential_analized > cutoff[0]]
        real_current = real_current[potential_analized > cutoff[0]]
        potential_analized = potential_analized [potential_analized >cutoff[0]]

        peaks, _ = find_peaks(current_analized, distance = 0.3//pot_dif, width = 0.03//pot_dif)





        if len(peaks) == 1:
            cur_peak = current_analized[peaks][0]
            pot_peak = potential_analized[peaks][0]
            # self.dataFrame.loc[idx,y+'_current_max'] = current_analized[peaks]
            # self.dataFrame.loc[idx,'linSubstract_'+ x+'_current_max'] = potential_analized[peaks]
            # current_peak_list.append(current_analized[peaks])
        else:
            current_subanalized = current_analized[potential_analized<0.053]
            potential_subanalized = potential_analized[potential_analized<0.053]
            current_subanalized = current_subanalized[potential_subanalized>0.003]
            potential_subanalized = potential_subanalized[potential_subanalized>0.003]

            cur_peak = np.max(current_subanalized)
            pot_peak = potential_subanalized[np.argmax(current_subanalized)]

        self.dataFrame.loc[idx, y+'_current_max'] = cur_peak
        self.dataFrame.loc[idx,'linSubstract_'+ x+'_current_max'] = pot_peak
        current_peak_list.append(cur_peak)
        # #
        # plt.plot(potential_analized,current_analized)
        # plt.plot(pot_peak,cur_peak, color = 'C4',label = stest['label']+ ' ' + str(round(cur_peak*1e8,2)))
        # plt.legend()
        # plt.show()

    return current_peak_list
def find_peak_general_paper_substraction(self, cutoff=0.8, negative_fit_potential_value = -0.2, positive_fit_potential_value = 0.2 , x = 'measurement_up_potential', y = 'measurement_up_current'):

    """
        Extended find max function.
            - Identifies current local maxima (ie current peak)
            - Identifies current local minima post peak

        DataFrame storage params:
            i_current_max: current of local maxima
            v_current_max: voltage of local maxima
            v_current_min_pp: voltage of local minima post peak
            n_cutoff_adjusts: how many cutoff adjusts needed to find local maxima (maybe interesting, yet unknown)
    """
    df = self.dataFrame
    current_linSubstract_list = []

    for idx, stest in self.dataFrame.iterrows():

        # sys.stdout.write('\rExecute find_peak {}/{}'.format(idx + 1, df.shape[0]))

        current = stest[y]
        potential = stest[x]

        stest_cutoff = cutoff
        n_adjust = 0

        # Redefine stest_cutoff as long as current peak is not in range (±50mV).
        while True:
            current_in_range = current[(potential > -0.2) & (potential < stest_cutoff)]
            potential_in_range = potential[(potential > -0.2) & (potential < stest_cutoff)]

            if len(potential_in_range) > 10:
                # check if max current is close the stest_cutoff
                arg_max_current = current_in_range.argmax()
                potential_max_current = potential_in_range[current_in_range.argmax()]
                if potential_max_current + 0.05 > stest_cutoff:

                    stest_cutoff -= 0.05
                    n_adjust += 1

                else:
                    df.loc[idx, y+'_current_max'] = current_in_range.max()
                    df.loc[idx, x+'_current_max'] = potential_max_current
                    df.loc[idx, y+'_cutoff_adjusts'] = n_adjust

                    # Find the minimal current post peak
                    current_post_peak = current_in_range[potential_in_range > potential_max_current]
                    potential_post_peak = potential_in_range[potential_in_range > potential_max_current]
                    potential_min_current_pp = potential_post_peak[current_post_peak.argmin()]
                    current_min_current_pp = current_post_peak[current_post_peak.argmin()]
                    df.loc[idx, x+'_current_min_pp'] = potential_min_current_pp
                    df.loc[idx, y+'_current_min_pp'] = current_min_current_pp

                    x1 = potential[np.argmin(np.abs(potential-negative_fit_potential_value))]
                    x2 = potential_min_current_pp

                    y1 = current[np.argmin(np.abs(potential-negative_fit_potential_value))]
                    y2 = current_min_current_pp


                    m = (y2 - y1) / (x2 - x1)
                    b = y1 - m * x1

                    current_linSubstract = current - (m * potential + b)
                    current_linSubstract_list.append(current_linSubstract)


                    df.loc[idx,'linSubstract_'+ y+'_current_max'] = current_in_range.max() - m * potential_max_current + b




                    break;
            else:
                # Define what should we do if no peak is found
                df.loc[idx, y+'_current_max'] = -1
                df.loc[idx, x+'_current_max'] = -1
                df.loc[idx, x+'_current_min_pp'] = -1
                df.loc[idx, y+'_current_min_pp'] = -1
                df.loc[idx, y+'_cutoff_adjusts'] = n_adjust
                # print('No peak found for {}'.format(stest.label))




                x1 = potential[np.argmin(np.abs(potential-negative_fit_potential_value))]
                x2 = potential[np.argmin(np.abs(potential-positive_fit_potential_value))]

                y1 = current[np.argmin(np.abs(potential-negative_fit_potential_value))]
                y2 = current[np.argmin(np.abs(potential-positive_fit_potential_value))]

                m = (y2 - y1) / (x2 - x1)
                b = y1 - m * x1

                current_linSubstract = current - (m * potential + b)
                current_linSubstract_list.append(current_linSubstract)


                current_analysis = current_linSubstract[potential<x2]
                potential_analysis = potential[potential<x2]
                current_analysis = current_analysis[potential_analysis>x1]
                df.loc[idx,'linSubstract_'+ y+'_current_max'] = np.max(current_analysis)




                break;

    data_linSubstract= pd.DataFrame({'linSubstract_'+y: current_linSubstract_list})
    self.dataFrame = self.dataFrame.join(data_linSubstract)



    return

def find_peak_general(self, cutoff=0.8,x = 'measurement_up_potential', y = 'measurement_up_current'):
    """
        Extended find max function.
            - Identifies current local maxima (ie current peak)
            - Identifies current local minima post peak

        DataFrame storage params:
            i_current_max: current of local maxima
            v_current_max: voltage of local maxima
            v_current_min_pp: voltage of local minima post peak
            n_cutoff_adjusts: how many cutoff adjusts needed to find local maxima (maybe interesting, yet unknown)
    """
    df = self.dataFrame
    for idx, stest in self.dataFrame.iterrows():

        # sys.stdout.write('\rExecute find_peak {}/{}'.format(idx + 1, df.shape[0]))

        current = stest[y]
        potential = stest[x]

        stest_cutoff = cutoff
        n_adjust = 0

        # Redefine stest_cutoff as long as current peak is not in range (±50mV).
        while True:
            current_in_range = current[(potential > -0.2) & (potential < stest_cutoff)]
            potential_in_range = potential[(potential > -0.2) & (potential < stest_cutoff)]

            if len(potential_in_range) > 10:
                # check if max current is close the stest_cutoff
                arg_max_current = current_in_range.argmax()
                potential_max_current = potential_in_range[current_in_range.argmax()]
                if potential_max_current + 0.05 > stest_cutoff:

                    stest_cutoff -= 0.05
                    n_adjust += 1

                else:
                    df.loc[idx, y+'_current_max'] = current_in_range.max()
                    df.loc[idx, x+'_current_max'] = potential_max_current
                    df.loc[idx, y+'_cutoff_adjusts'] = n_adjust

                    # Find the minimal current post peak
                    current_post_peak = current_in_range[potential_in_range > potential_max_current]
                    potential_post_peak = potential_in_range[potential_in_range > potential_max_current]
                    potential_min_current_pp = potential_post_peak[current_post_peak.argmin()]
                    current_min_current_pp = current_post_peak[current_post_peak.argmin()]
                    df.loc[idx, x+'_current_min_pp'] = potential_min_current_pp
                    df.loc[idx, y+'_current_min_pp'] = current_min_current_pp

                    break;
            else:
                # Define what should we do if no peak is found
                df.loc[idx, y+'_current_max'] = -1
                df.loc[idx, x+'_current_max'] = -1
                df.loc[idx, x+'_current_min_pp'] = -1
                df.loc[idx, y+'_current_min_pp'] = -1
                df.loc[idx, y+'_cutoff_adjusts'] = n_adjust
                # print('No peak found for {}'.format(stest.label))

                break;

    return

def normalize(self,y = 'measurement_up_current'):
    current_list = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        current = (current/current[0])
        current_list.append(current)

    data_nomralized = pd.DataFrame({'normalized_'+y: current_list})
    self.dataFrame = self.dataFrame.join(data_nomralized)

def normalize_by_reference_peak(self,y = 'measurement_up_current'):
    current_list = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        current = (current/self.dataFrame['reference_measurement_up_current_max_current'].values[i])
        current_list.append(current)

    data_nomralized = pd.DataFrame({'normalized_by_ref_'+y: current_list})
    self.dataFrame = self.dataFrame.join(data_nomralized)




def find_peak(self, cutoff=0.8):
    """
        Extended find max function.
            - Identifies current local maxima (ie current peak)
            - Identifies current local minima post peak

        DataFrame storage params:
            i_current_max: current of local maxima
            v_current_max: voltage of local maxima
            v_current_min_pp: voltage of local minima post peak
            n_cutoff_adjusts: how many cutoff adjusts needed to find local maxima (maybe interesting, yet unknown)
    """
    df = self.dataFrame
    for idx, stest in self.dataFrame.iterrows():

        # sys.stdout.write('\rExecute find_peak {}/{}'.format(idx + 1, df.shape[0]))

        current = stest['measurement_up_current']
        potential = stest['measurement_up_potential']

        stest_cutoff = cutoff
        n_adjust = 0

        # Redefine stest_cutoff as long as current peak is not in range (±50mV).
        while True:
            current_in_range = current[(potential > -0.2) & (potential < stest_cutoff)]
            potential_in_range = potential[(potential > -0.2) & (potential < stest_cutoff)]

            if len(potential_in_range) > 10:
                # check if max current is close the stest_cutoff
                arg_max_current = current_in_range.argmax()
                potential_max_current = potential_in_range[current_in_range.argmax()]
                if potential_max_current + 0.05 > stest_cutoff:

                    stest_cutoff -= 0.05
                    n_adjust += 1

                else:
                    df.loc[idx, 'i_current_max'] = current_in_range.max()
                    df.loc[idx, 'v_current_max'] = potential_max_current
                    df.loc[idx, 'n_cutoff_adjusts'] = n_adjust

                    # Find the minimal current post peak
                    current_post_peak = current_in_range[potential_in_range > potential_max_current]
                    potential_post_peak = potential_in_range[potential_in_range > potential_max_current]
                    potential_min_current_pp = potential_post_peak[current_post_peak.argmin()]
                    current_min_current_pp = current_post_peak[current_post_peak.argmin()]
                    df.loc[idx, 'v_current_min_pp'] = potential_min_current_pp
                    df.loc[idx, 'i_current_min_pp'] = current_min_current_pp

                    break;
            else:
                # Define what should we do if no peak is found
                df.loc[idx, 'i_current_max'] = -1
                df.loc[idx, 'v_current_max'] = -1
                df.loc[idx, 'v_current_min_pp'] = -1
                df.loc[idx, 'i_current_min_pp'] = -1
                df.loc[idx, 'n_cutoff_adjusts'] = n_adjust
                # print('No peak found for {}'.format(stest.label))

                break;

    return self.dataFrame.i_current_max.values
def linear_substraction(self, cutoff=[-0.147,0.203], x = 'measurement_up_potential', y = 'measurement_up_current',original_bounds = ([0,0], [0.5e-6,0.5e-6])):


    current_linSubstract_list = []
    for idx, stest in self.dataFrame.iterrows():
        current = stest[y]
        potential = stest[x]


        current_analyzed= current[potential< cutoff[1]]
        potential_analyzed= potential[potential< cutoff[1]]

        current_analyzed  = current_analyzed [potential_analyzed > cutoff[0]]
        potential_analyzed = potential_analyzed [potential_analyzed >cutoff[0]]

        # p = np.polyfit(potential_analyzed,current_analyzed, 1)
        # current_bg = np.polyval(p, current_analyzed)


        scaler_x = StandardScaler()
        scaler_y = StandardScaler()
        potential_analyzed_scaled = scaler_x.fit_transform(potential_analyzed.reshape(-1, 1)).flatten()
        current_analyzed_scaled = scaler_y.fit_transform(current_analyzed.reshape(-1, 1)).flatten()

        # Adjust bounds for scaled data

        scaled_bounds = (original_bounds[0] * scaler_x.scale_ / scaler_y.scale_,
                         original_bounds[1] * scaler_x.scale_ / scaler_y.scale_)

        # Fit the scaled data
        p, conv = curve_fit(lin_fit, potential_analyzed_scaled, current_analyzed_scaled, bounds=scaled_bounds)

        # Unscale the parameters
        a_unscaled = p[0] * (scaler_y.scale_ / scaler_x.scale_)
        b_unscaled = scaler_y.mean_ - a_unscaled * scaler_x.mean_

        # Apply the unscaled parameters to your original data
        current_bg_analyzed = lin_fit(potential_analyzed, a_unscaled, b_unscaled)
        current_sub_analyzed = current_analyzed - current_bg_analyzed

        # Assuming 'potential' and 'current' are other data sets you're working with
        current_bg = lin_fit(potential, a_unscaled, b_unscaled)
        current_sub = current - current_bg - np.min(current_sub_analyzed)
        current_linSubstract_list.append(current_sub)


        # bounds = (0,1e-6)
        # p, conv = curve_fit(lin_fit,potential_analyzed,current_analyzed, bounds = bounds)
        #
        # #current_bg = lin_fit(potential_analyzed,p[0],p[1])
        # current_bg_analyzed = lin_fit(potential_analyzed,p[0],p[1])
        # current_sub_analyzed = current_analyzed-current_bg_analyzed
        #
        # current_bg = lin_fit(potential,p[0],p[1])
        # current_sub = current - current_bg-np.min(current_sub_analyzed)
        # current_linSubstract_list.append(current_sub)
        #
        # plt.plot(potential_analyzed,current_analyzed,label ='data')
        # plt.plot(potential,current_bg, label = 'bg: '+str(np.round(a_unscaled *1e6,4))+' ' +str(np.round(b_unscaled *1e6,4)))
        # plt.plot(potential,current_sub, label ='substraced')
        # plt.xlim([-0.2,0.2])
        # plt.ylim([np.min(current_sub), 2* np.max(current_analyzed)])
        # plt.legend()
        # plt.show()

    data_linSubstract= pd.DataFrame({'linSubstract_'+y: current_linSubstract_list})
    self.dataFrame = self.dataFrame.join(data_linSubstract)


def exponential_substraction(self, cutoff=[-0.2,0.15], x = 'measurement_up_potential', y = 'measurement_up_current'):


    current_linSubstract_list = []
    for idx, stest in self.dataFrame.iterrows():
        current = stest[y]
        potential = stest[x]


        current_analyzed= current[potential< cutoff[1]]
        potential_analyzed= potential[potential< cutoff[1]]

        current_analyzed  = current_analyzed [potential_analyzed > cutoff[0]]
        potential_analyzed = potential_analyzed [potential_analyzed >cutoff[0]]

        # p = np.polyfit(potential_analyzed,current_analyzed, 1)
        # current_bg = np.polyval(p, current_analyzed)


        scaler_x = StandardScaler()
        scaler_y = StandardScaler()
        potential_analyzed_scaled = scaler_x.fit_transform(potential_analyzed.reshape(-1, 1)).flatten()
        current_analyzed_scaled = scaler_y.fit_transform(current_analyzed.reshape(-1, 1)).flatten()

        # # Adjust bounds for scaled data
        # original_bounds = ([0,0], [1e-6,1e-6])
        # scaled_bounds = (original_bounds[0] * scaler_x.scale_ / scaler_y.scale_,
        #                  original_bounds[1] * scaler_x.scale_ / scaler_y.scale_)


        p0_unscaled = [1e-6, 5, 1e-6, 1e-6]

        # Scale the parameters
        p0_scaled = [
            p0_unscaled[0] / scaler_y.scale_,                # Scale 'a'
            p0_unscaled[1] / scaler_x.scale_,                # Scale 'b'
            p0_unscaled[2] * scaler_x.scale_ / scaler_y.scale_,  # Scale 'm'
            p0_unscaled[3] / scaler_y.scale_                # Scale 'c'
        ]

        # Fit the scaled data
        p, conv = curve_fit(exp_lin_fit, potential_analyzed_scaled, current_analyzed_scaled, p0 = p0_scaled)

        # Unscale the parameters
        # This step may need adjustment based on your specific data and scaling
        a_unscaled = p[0] / np.exp(p[1] * scaler_x.mean_)
        b_unscaled = p[1] / scaler_x.scale_

        # Apply the unscaled parameters to your original data
        current_bg_analyzed = exp_fit(potential_analyzed, a_unscaled, b_unscaled)
        current_sub_analyzed = current_analyzed - current_bg_analyzed

        # Assuming 'potential' and 'current' are other data sets you're working with
        current_bg = exp_fit(potential, a_unscaled, b_unscaled)
        current_sub = current - current_bg - np.min(current_sub_analyzed)
        current_linSubstract_list.append(current_sub)




        plt.plot(potential_analyzed,current_analyzed,label ='data')
        plt.plot(potential,current_bg, label = 'bg: '+str(round(p[0]*1e6,4))+' ' +str(round(p[1]*1e6,4)))
        plt.plot(potential,current_sub, label ='substraced')
        plt.xlim([-0.2,0.2])
        plt.ylim([np.min(current_sub), 2* np.max(current_analyzed)])
        plt.legend()
        plt.show()

    data_linSubstract= pd.DataFrame({'linSubstract_'+y: current_linSubstract_list})
    self.dataFrame = self.dataFrame.join(data_linSubstract)


def linear_gauss_substraction(self, cutoff=[-0.2,0.25], x = 'measurement_up_potential', y = 'measurement_up_current'):


    current_linSubstract_list = []
    for idx, stest in self.dataFrame.iterrows():
        current = stest[y]
        potential = stest[x]


        current_analyzed= current[potential< cutoff[1]]
        potential_analyzed= potential[potential< cutoff[1]]

        current_analyzed  = current_analyzed [potential_analyzed > cutoff[0]]
        potential_analyzed = potential_analyzed [potential_analyzed >cutoff[0]]

        # p = np.polyfit(potential_analyzed,current_analyzed, 1)
        # current_bg = np.polyval(p, current_analyzed)



        # Initialize scalers and scale the data
        scaler_x = StandardScaler()
        scaler_y = StandardScaler()
        potential_analyzed_scaled = scaler_x.fit_transform(potential_analyzed.reshape(-1, 1)).flatten()
        current_analyzed_scaled = scaler_y.fit_transform(current_analyzed.reshape(-1, 1)).flatten()

        # Set initial guess for the parameters
        guess = np.array([1e-7, 1e-7, 1e-6, 0, 0.1])  # Adjust this as needed

        # Fit the scaled data
        p, conv = curve_fit(combined_fit, potential_analyzed_scaled, current_analyzed_scaled, p0=guess)

        # Unscale only the linear parameters
        m_unscaled = p[0] * (scaler_y.scale_ / scaler_x.scale_)
        b_unscaled = scaler_y.mean_ - m_unscaled * scaler_x.mean_

        # Use the unscaled linear parameters and original Gaussian parameters
        current_bg_analyzed = combined_fit(potential_analyzed, m_unscaled, b_unscaled, p[2], p[3], p[4])
        current_sub_analyzed = current_analyzed - current_bg_analyzed

        current_bg = combined_fit(potential, m_unscaled, b_unscaled, p[2], p[3], p[4])
        current_sub = current - current_bg - np.min(current_sub_analyzed)
        current_linSubstract_list.append(current_sub)

        # guess = np.asarray([[1e-7,1e-7,1e-6,0,0.1]])
        # p, conv = curve_fit(combined_fit,potential_analyzed,current_analyzed, p0=guess)
        # #
        # current_bg = lin_fit(potential_analyzed,p[0],p[1])
        # current_bg_analyzed = lin_fit(potential_analyzed,p[0],p[1])
        # current_sub_analyzed = current_analyzed-current_bg_analyzed
        # #
        # current_bg = lin_fit(potential,p[0],p[1])
        # current_sub = current - current_bg-np.min(current_sub_analyzed)
        # current_linSubstract_list.append(current_sub)

        plt.plot(potential_analyzed,current_analyzed,label ='data')
        plt.plot(potential,current_bg, label = 'bg')
        plt.plot(potential,current_sub, label ='substraced')
        plt.xlim([-0.2,0.2])
        plt.ylim([np.min(current_sub), 2* np.max(current_analyzed)])
        plt.legend()
        plt.show()

    data_linSubstract= pd.DataFrame({'linSubstract_'+y: current_linSubstract_list})
    self.dataFrame = self.dataFrame.join(data_linSubstract)

def find_peak(self, cutoff=0.8):
    """
        Extended find max function.
            - Identifies current local maxima (ie current peak)
            - Identifies current local minima post peak

        DataFrame storage params:
            i_current_max: current of local maxima
            v_current_max: voltage of local maxima
            v_current_min_pp: voltage of local minima post peak
            n_cutoff_adjusts: how many cutoff adjusts needed to find local maxima (maybe interesting, yet unknown)
    """
    df = self.dataFrame
    for idx, stest in self.dataFrame.iterrows():

        # sys.stdout.write('\rExecute find_peak {}/{}'.format(idx + 1, df.shape[0]))

        current = stest['measurement_up_current']
        potential = stest['measurement_up_potential']

        stest_cutoff = cutoff
        n_adjust = 0

        # Redefine stest_cutoff as long as current peak is not in range (±50mV).
        while True:
            current_in_range = current[(potential > -0.2) & (potential < stest_cutoff)]
            potential_in_range = potential[(potential > -0.2) & (potential < stest_cutoff)]

            if len(potential_in_range) > 10:
                # check if max current is close the stest_cutoff
                arg_max_current = current_in_range.argmax()
                potential_max_current = potential_in_range[current_in_range.argmax()]
                if potential_max_current + 0.05 > stest_cutoff:

                    stest_cutoff -= 0.05
                    n_adjust += 1

                else:
                    df.loc[idx, 'i_current_max'] = current_in_range.max()
                    df.loc[idx, 'v_current_max'] = potential_max_current
                    df.loc[idx, 'n_cutoff_adjusts'] = n_adjust

                    # Find the minimal current post peak
                    current_post_peak = current_in_range[potential_in_range > potential_max_current]
                    potential_post_peak = potential_in_range[potential_in_range > potential_max_current]
                    potential_min_current_pp = potential_post_peak[current_post_peak.argmin()]
                    current_min_current_pp = current_post_peak[current_post_peak.argmin()]
                    df.loc[idx, 'v_current_min_pp'] = potential_min_current_pp
                    df.loc[idx, 'i_current_min_pp'] = current_min_current_pp

                    break;
            else:
                # Define what should we do if no peak is found
                df.loc[idx, 'i_current_max'] = -1
                df.loc[idx, 'v_current_max'] = -1
                df.loc[idx, 'v_current_min_pp'] = -1
                df.loc[idx, 'i_current_min_pp'] = -1
                df.loc[idx, 'n_cutoff_adjusts'] = n_adjust
                # print('No peak found for {}'.format(stest.label))

                break;

    return self.dataFrame.i_current_max.values


def lin_fit(x,a,b):
    return a*x+b
def exp_lin_fit(x,a,b,m,c):
    return a*np.exp(b*x)+m*x + c
def exp_fit(x,a,b):
    return a*np.exp(b*x)

def combined_fit(x, m, b, A, B, C):
    linear_part = m * x + b
    gaussian_part = A * np.exp(-0.5 * ((x - B) / C) ** 2)
    return linear_part + gaussian_part

def fit_F12(self):
    """
    Uses the F12 fit algorithm to fit the readout.
    The Features of F12 are:
        * Use only f12 fit function.
        * Limit the fit range to the gold peak region.
        * Provide initial guess values to the peak. These values come from peak_find
    """
    df = self.dataFrame
    # Go through all measurements within the df.
    for idx, stest in df.iterrows():
        print('\rExecute fit_F12 algorithm {}/{}'.format(idx + 1, df.shape[0]))
        label = stest.label
        directory = stest.directory

        # Check if the peak is already detected.
        if 'v_current_max' not in df.columns:
            raise ValueError('Execute find_peak first! Thank youuuu :-)')

        # Limit range of interest by using find_peak function
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max

        # Check if a peak could be identified.
        if stest.v_current_max == -1:
            # If no peak is found -> go to next measurement
            print('No Peak found for {}'.format(label))
            continue

        # Specify the fit range (potential range of interest)
        pot_range_min_fit = max(-0.2, vcmax - 1.5 * (vcmin_pp - vcmax))
        pot_range_max_fit = vcmax + 1.5 * (vcmin_pp - vcmax)

        current = stest.measurement_up_current
        potential = stest.measurement_up_potential
        x_fit_range = potential[(potential > pot_range_min_fit) & (potential < pot_range_max_fit)]
        y_fit_range = current[(potential > pot_range_min_fit) & (potential < pot_range_max_fit)]

        # Provide fit with initial guess values.
        # Fit parameters are f(a,b,e,sigma, mu).
        p0 = (1e-6, 1e-6, 1e-6, (vcmin_pp - vcmax) / 3, vcmax)

        # Run the fit algorithm
        try:
            popt_obj, pcov = curve_fit(
                lambda x, a, b, e, sigma, mu: f12(x, a=a, b=b, c=0, d=0, e=e, sigma=sigma, mu=mu), x_fit_range,
                y_fit_range, maxfev=50000, p0=p0)
            a, b, e, sigma, mu = popt_obj
            c = d = 0
        except:
            print('Fit failed for measurement {} --> parameters are set to 0'.format(label))
            a = b = c = d = e = sigma = mu = 0
        # Store the found parameters in the df
        fit_parameters = {
            'algorithm': 'F12',
            'a': a,
            'b': b,
            'c': c,
            'd': d,
            'e': e,
            'sigma': sigma,
            'mu': mu
        }
        print(fit_parameters)
        df.loc[idx, fit_parameters['algorithm'] + '_params'] = [fit_parameters]


def find_charge_gauss(
        self,
        bounds=((-np.inf, -np.inf, -np.inf, -np.inf, -np.inf, 0, 0),
                (np.inf, np.inf, 1e-5, np.inf, np.inf, 0.2, 0.4)),
        save_dir=None

):
    charge = []
    pot = 0
    cur = 1

    for i in range(self.dataFrame.shape[0]):
        directory = self.dataFrame['directory'].values[i]
        label = self.dataFrame['label'].values[i]
        current = self.dataFrame['measurement_up_current'].values[i]
        potential = self.dataFrame['measurement_up_potential'].values[i]

        fit_start = np.argmin(abs(potential + 0.2))
        fit_end = np.argmin(abs(potential - 0.8))

        x = potential[fit_start:fit_end]
        y = current[fit_start:fit_end]

        popt, _ = curve_fit(objective, x, y, maxfev=50000, bounds=bounds)
        a, b, c, d, e, omega, mu = popt  # define a sequence of inputs between the smallest and largest known inputs

        print(str(i) + " - a:" + str(a) + " b:" + str(b) + " c:" + str(c) + " d:" + str(d))

        x = potential
        y = current
        x_line = x
        # calculate the output for the range
        y_line = objective(x_line, a, b, c, d, e, omega, mu)

        y_gauss = gauss(x_line, e, omega, mu)

        fig1 = plt.figure()

        # plt.xlim(-0.2, 0.6)
        plt.plot(x, y * 1000000, '-', label='data')
        plt.plot(x_line, y_line * 1000000, '--', color='red', label='fit')
        plt.plot(x_line, y_gauss * 1000000, '--', color='blue', label='gauss')

        plt.grid(color='grey', linestyle=(0, (10, 20)), linewidth=0.2)
        plt.xlabel('potential [V]')
        plt.ylabel('current [uA]')
        plt.title(label)
        plt.legend()
        if save_dir is None:
            save_dir = directory
            label = ''
        else:
            label += '_'
        fig1.savefig(save_dir + label + 'gauss_fit' + '.png', dpi=600, format='png')
        # plt.show()
        plt.close()

        tot_charge = e * 10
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


def find_tot_max_prescan(self):
    """find the maximum current ant the peak potential and addds it to the dataframe"""

    max_current = []
    peak_potential = []

    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame['prescan_up_current'].values[i]

        max_current.append(np.max(current))

    data_max_current = pd.DataFrame({'tot max current prescan': max_current})

    self.dataFrame = self.dataFrame.join(data_max_current)
    return np.asarray(max_current)


def get_charge_F12(self, smoothen_data=True, scan_speed=0.1):
    """
    Calculates the charge (area) beneath the gold peak.
    Stores charge q in column 'charge_peak_F12' in df.
    How to proceed:
        (1) Add measurements to df using add function
        (2) Run this get_charge_F12 function
        (3) optional: Plot the fits using the plot_fits function

    ! You do not need to run other processing functions before !

    Charge q = I*t = I*V * 1/scanspeed
    where I*V is area beneath the curve.

    Scan speed is per default 0.1V/s

    Parameters
    ----------
    smoothen_data : boolean, optional
        Smoothen (filter) data before the fit if True. The default is True.
    scan_speed : int, optional
        The scan speed during the measurement. The default is 0.1 V/s.

    Returns
    ----------
    df with label and charge q.
    """
    df = self.dataFrame
    # Filter data if needed.
    if smoothen_data:
        try:
            self.smoothen_data('measurement_up_current')
        except:
            pass
    # Find peak if needed.
    if 'v_current_max' not in df.columns:
        self.find_peak()

    # Fit the data if needed.
    if 'F12_params' not in df.columns:
        self.fit_F12()

    # Go through the whole dataframe and calculate the charge.

    for idx, stest in df.iterrows():
        try:
            fit_parameters = stest.F12_params
            e = fit_parameters['e']
            sigma = fit_parameters['sigma']
            charge = e * 1 / scan_speed

            # It can happen that the algorithm finds a negative charge and a negative sigma, yet the gaussian peak is 'positive'.
            if np.sign(sigma * charge) == 1:
                charge = abs(charge)
            else:
                raise ValueError
            # Store charge in df
            df.loc[idx, 'charge_peak_F12'] = charge

        except:
            print('Error for {}: No charge found -> Set charge to 0.'.format(stest.label))
            df.loc[idx, 'charge_peak_F12'] = 0

    print(df[['label', 'charge_peak_F12']])
    return df[['label', 'charge_peak_F12']]


def get_charge_F12_fix_peak(self, smoothen_data=True, scan_speed=0.1):
    """
    Calculates the charge (area) beneath the gold peak.
    Stores charge q in column 'charge_peak_F12' in df.
    How to proceed:
        (1) Add measurements to df using add function
        (2) Run this get_charge_F12 function
        (3) optional: Plot the fits using the plot_fits function

    ! You do not need to run other processing functions before !

    Charge q = I*t = I*V * 1/scanspeed
    where I*V is area beneath the curve.

    Scan speed is per default 0.1V/s

    Parameters
    ----------
    smoothen_data : boolean, optional
        Smoothen (filter) data before the fit if True. The default is True.
    scan_speed : int, optional
        The scan speed during the measurement. The default is 0.1 V/s.

    Returns
    ----------
    df with label and charge q.
    """
    df = self.dataFrame
    # Filter data if needed.
    if smoothen_data:
        try:
            self.smoothen_data('measurement_up_current')
        except:
            pass
    # Find peak if needed.
    if 'v_current_max' not in df.columns:
        self.find_peak()

    # Fit the data if needed.
    if 'f12_limR_iniG_fixP_params' not in df.columns:
        self.exploration_fit(objective='f12', fix_peak=(True), initial_guess=(True), limit_range=(True))

    # Go through the whole dataframe and calculate the charge.

    for idx, stest in df.iterrows():
        try:
            fit_parameters = stest.f12_limR_iniG_fixP_params
            e = fit_parameters['e']
            sigma = fit_parameters['sigma']

            charge = e * 1 / scan_speed
            # It can happen that the algorithm finds a negative charge and a negative sigma, yet the gaussian peak is 'positive'.
            if np.sign(sigma * charge) == 1:
                charge = abs(charge)
            else:
                raise ValueError

            # Store charge in df
            df.loc[idx, 'charge_peak_F12_fixP'] = charge

        except:
            print('Error for {}: No charge found -> Set charge to 0.'.format(stest.label))
            df.loc[idx, 'charge_peak_F12_fixP'] = 0

    print(df[['label', 'charge_peak_F12_fixP']])
    return df[['label', 'charge_peak_F12_fixP']]


def evaluate_r_squared(self, evaluate_in_sigma_region=True, range_sigma=3):
    """
    Evaluates r2 for all fit parameters of all measurements in DF.
    r2 = sum of squared residuals in region.
    Store r2 as [fitlabel_]r_squared in df.

    Parameters
    ----------
    evaluate_in_sigma_region : boolean, optional
        Evaluate r_squared in [mu ± range_sigma * sigma] region if true. The default is True.
    range_sigma : int, optional
        range_sigma * sigma is range around mu for r2 evaluation. The default is 3.

    Returns
    -------
    None.

    """

    df = self.dataFrame
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute evaluate_r_squared {}/{}'.format(idx + 1, df.shape[0]))
        objectives = {
            'f123': f123,
            'F12': f12,
            'f23': f23
        }
        # Get the potential of the data points in that region
        current = stest.measurement_up_current
        potential = stest.measurement_up_potential

        # define peak range
        vcmax = stest.v_current_max
        vcmin_pp = stest.v_current_min_pp
        icmax = stest.i_current_max

        # Range for overview and fit
        pot_range_min_fit = vcmax - 0.8 * (vcmin_pp - vcmax)
        pot_range_max_fit = vcmax + 0.8 * (vcmin_pp - vcmax)

        for fit_props in filter(lambda col: 'params' in col, df.columns):
            try:
                fit_params = stest[fit_props]
                objective_label = fit_params['algorithm']
                params_values = list(fit_params.values())[1:]

                if not evaluate_in_sigma_region:
                    pot_range_min_fit = fit_params['mu'] - range_sigma * fit_params['sigma']
                    pot_range_max_fit = fit_params['mu'] + range_sigma * fit_params['sigma']

                x_potential = potential[(potential > pot_range_min_fit) & (potential < pot_range_max_fit)]
                y_data = current[(potential > pot_range_min_fit) & (potential < pot_range_max_fit)]

                y_fit = f123(x_potential, *params_values)
                r_squared = sum((y_data - y_fit) ** 2)

                # Store params in df
                df.loc[idx, fit_props.replace('params', 'r_squared')] = r_squared

            except:
                print('Error in evaluate_r_squared for {} : {}'.format(stest.label, fit_props))
                df.loc[idx, fit_props.replace('params', 'r_squared')] = None


def readoutv2_integrate(self, pot_lower_bound=-0.25, pot_upper_bound=0):
    """
    Calculates the are beneath the curve in the given potential region.

    Returns
    -------
    None.

    """
    df = self.dataFrame

    fig, ax = plt.subplots(1)
    ax.set_xlabel('concentration')
    ax.set_ylabel('v2_integral')
    for idx, stest in df.iterrows():
        sys.stdout.write('\rExecute exploration_readoutv2_integrate {}/{}'.format(idx + 1, df.shape[0]))

        directory = stest.directory
        label = stest.label
        concentration = stest.concentration

        current = stest.measurement_up_current
        potential = stest.measurement_up_potential

        x_fit_range = potential[(potential > pot_lower_bound) & (potential < pot_upper_bound)]
        y_fit_range = current[(potential > pot_lower_bound) & (potential < pot_upper_bound)]

        sum_i = (y_fit_range).sum()
        val = abs(sum_i)
        df.loc[idx, 'v2_integral'] = val
    v2_integral_values = df['v2_integral'].values
    return v2_integral_values


def readout_integrate_zeroing(self, pot_difference=0.25, normalize=True, interval_time=0.0244, cutoff=0.1):
    """
    Calculates the area between the point where the signal crosses zero current and a point which is lower by a
    specified amount for the normalized current

    :param pot_difference: how much lower the lower bound for integration is than the upper bound (the upper bound is
    determined by where the signal crosses zero current)
    :param normalize: whether the normalized signal should be evaluated (otherwise, the signal as it was measured will
    be evaluated)
    :param interval_time: the time between to sampling points (in seconds)
    :param cutoff: the cutoff below which the zero crossing is searched
    :return: the integral values
    """

    df = self.dataFrame
    lower_peak = self.find_lower_peak(data='cv_scan', threshold=0.0, cutoff=cutoff)

    for idx, stest in df.iterrows():
        pot_upper_bound = lower_peak[idx]
        pot_lower_bound = pot_upper_bound - pot_difference

        current = stest.measurement_up_current
        if normalize:
            current = (current / current[0])
        potential = stest.measurement_up_potential

        # x_fit_range = potential[(potential > pot_lower_bound) & (potential < pot_upper_bound)]
        y_fit_range = current[(potential > pot_lower_bound) & (potential < pot_upper_bound)]

        sum_i = y_fit_range.sum()
        val = abs(sum_i) * interval_time
        df.loc[idx, 'integrated_signal'] = val
    integral_values = df['integrated_signal'].values
    return integral_values


def readout_integrate_normalized(self, pot_lower_bound=-0.25, pot_upper_bound=0, interval_time=0.0244):
    """
    Calculates the area between 0 V and a specified negative potential value (default -0.25 V) for the normalized current

    :param pot_difference: how much lower the lower bound for integration is than the upper bound (the upper bound is
    determined by where the signal crosses zero current)
    :param normalize: whether the normalized signal should be evaluated (otherwise, the signal as it was measured will
    be evaluated)
    :param interval_time: the time between to sampling points (in seconds)
    :return: the integral values
    """

    df = self.dataFrame

    for idx, stest in df.iterrows():
        current = stest.measurement_up_current
        current = (current / current[0])
        potential = stest.measurement_up_potential

        # x_fit_range = potential[(potential > pot_lower_bound) & (potential < pot_upper_bound)]
        y_fit_range = current[(potential > pot_lower_bound) & (potential < pot_upper_bound)]

        sum_i = y_fit_range.sum()
        val = abs(sum_i) * interval_time
        df.loc[idx, 'integrated_signal'] = val
    integral_values = df['integrated_signal'].values
    return integral_values


def get_OCP_values(self, mes_nr='first'):
    """
    get the OCP values for all measurements

    :param mes_nr: the number of the OCP measurements if more than one was conducted and added
    :return: the OCP values for all runs
    """

    OCP_values = []

    for i in range(self.dataFrame.shape[0]):
        value = self.dataFrame['OCP_value_' + mes_nr].values[i]
        OCP_values.append(np.max(value))

    return np.asarray(OCP_values)


def get_plating_potentials(self):
    """get the plating potentials for all measurements"""

    plating_pots = []

    for i in range(self.dataFrame.shape[0]):
        value = self.dataFrame['plating_potential'].values[i]
        plating_pots.append(np.max(value))

    return np.asarray(plating_pots)

#%%
