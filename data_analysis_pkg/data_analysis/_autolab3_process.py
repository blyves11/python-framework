import sys
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from .objectives import f1, f2, f3, f12, f23, f123, objective, exp_only, gauss


# =============================================================================
# Processing functions
# =============================================================================


def data_processing(self, window_size=15, cutoff=0.3, r=0.1, lower_pot = -0.4, interval_time = 0.0244, threshold=0,
                    standard_cathodic_background_potential = -0.38, normalized_signal_current = 0.05):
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

    #sorting data according to concentration
    self.dataFrame.sort_values("concentration")

    # preprocessing data
    self.smoothen_data('measurement_up_current', window_size=window_size)
    self.adjust_for_local_min(cutoff=cutoff,x = 'measurement_up_potential', y = 'smooth_measurement_up_current')
    self.normalize('smooth_measurement_up_current')

    # computing anodic and cathodic signals
    self.find_peak_general(cutoff=cutoff, x = 'measurement_up_potential', y = 'smooth_measurement_up_current')
    self.cathodic_integral(x_name = 'measurement_up_potential', y_name = 'normalized_smooth_measurement_up_current',lower_pot=lower_pot, interval_time=interval_time)
    self.cathodic_signal(normalized_signal_current = normalized_signal_current, x_name = 'measurement_up_potential', y_name = 'normalized_smooth_measurement_up_current')
    df = self.dataFrame

    # if no peaks or negative peaks, set to 0 and overwrite dataframe
    self.dataFrame.measurement_up_current_current_max = df["smooth_measurement_up_current_current_max"].apply(lambda x: 0 if x <= threshold else x)
    self.dataFrame = self.dataFrame.reindex(columns=[*self.dataFrame.columns.tolist(),'anodic_mean', 'anodic_std','cathodic_mean','cathodic_std','cathodic_background_subtracted','cathodic_background_subtracted_mean','cathodic_background_subtracted_std','weighted_mean', 'weighted_std'])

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

        peak_list = np.array(df[df[label_buffer] == cond][["smooth_measurement_up_current_current_max"]])
        anodic_mean = np.mean(peak_list)
        anodic_std = np.std(peak_list)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'anodic_mean'] = anodic_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'anodic_std'] = anodic_std
        print(f'Data for condition: {cond}\n')
        num_peak = int((peak_list>0).sum())
        print(f'Anodic signal:')
        print(f'There are {num_peak} peaks')
        print(f'Mean: {anodic_mean:.2e}')
        print(f'Standard Deviation: {anodic_std:.2e}')
        if np.mean(peak_list) == 0:
            print(f'CV cannot be computed because mean is zero\n')
        else:
            print(f'CV: {anodic_std / anodic_mean * 100:.1f}%\n')

        integral_list = np.array(df[df[label_buffer] == cond][["integrated_norm_signal"]])
        cathodic_integral_mean = np.mean(integral_list)
        cathodic_integral_std = np.std(integral_list)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_integral_mean'] = cathodic_integral_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_integral_std'] = cathodic_integral_std
        print(f'Cathodic signal (integrated from {lower_pot}V):')
        print(f'Mean: {cathodic_integral_mean:.2e}')
        print(f'Standard Deviation: {cathodic_integral_std:.2e}')
        print(f'CV: {cathodic_integral_std / cathodic_integral_mean * 100:.1f}%\n')


        singal_list = np.array(df[df[label_buffer] == cond][["cathodic_signal"]])
        cathodic_mean = np.mean(singal_list)
        cathodic_std = np.std(singal_list)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_mean'] = cathodic_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_std'] = cathodic_std
        print(f'Cathodic signal (potential at normalized current {normalized_signal_current}):')
        print(f'Mean: {cathodic_mean:.2e}')
        print(f'Standard Deviation: {cathodic_std:.2e}')
        print(f'CV: {cathodic_std / cathodic_mean * 100:.1f}%\n')




    #background substraction
        concentrations = np.array(df[df[label_buffer] == cond][["concentration"]])
        background = standard_cathodic_background_potential
        for j, conc in enumerate(concentrations):
            if conc == 0:
                background = np.asarray(df[df[label_buffer] == cond][["cathodic_mean"]])[j]
                break
            else:
                background = standard_cathodic_background_potential

        cathodic_background_subtracted = np.array(df[df[label_buffer] == cond][["cathodic_signal"]]) - background
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_background_subtracted'] = cathodic_background_subtracted
        cathodic_background_subtracted_mean = np.mean(cathodic_background_subtracted)
        cathodic_background_subtracted_std = np.std(cathodic_background_subtracted)
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_background_subtracted_mean'] = cathodic_background_subtracted_mean
        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'cathodic_background_subtracted_std'] = cathodic_background_subtracted_std
        print(f'Cathodic signal (background subtracted {background}V):')
        print(f'Mean: {cathodic_background_subtracted_mean:.2e}')
        print(f'Median: {np.median(cathodic_background_subtracted):.2e}')
        print(f'Standard Deviation: {cathodic_background_subtracted_std:.2e}')
        print(f'CV: {cathodic_background_subtracted_std / cathodic_background_subtracted_mean * 100:.1f}%\n')



        # compute weighted signal

        all_peak_list = np.array(df[df[label_buffer] == cond][["smooth_measurement_up_current_current_max"]]).squeeze()
        all_integral_list = np.array(df[df[label_buffer] == cond][["cathodic_background_subtracted"]]).squeeze()

        if np.max(all_peak_list) == 0:
            combined_list = r * np.divide(all_integral_list, np.max(all_integral_list))
        else:
            combined_list = r * np.divide(all_integral_list, np.max(all_integral_list)) + \
                        (1 - r) * np.divide(all_peak_list,np.max(all_peak_list))


        # data_weighted = pd.DataFrame({'weighted_signal': combined_list})
        # self.dataFrame = self.dataFrame.join(data_weighted)
        #

        self.dataFrame.loc[self.dataFrame[label_buffer] == cond, 'weighted_signal'] = combined_list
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


def cathodic_signal(self,normalized_signal_current, x_name = 'measurement_up_potential', y_name = 'normalized_smooth_measurement_up_current', ):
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
    signal_list = []
    for i in range(self.dataFrame.shape[0]):
        signal =self.dataFrame[x_name].values[i][np.argmin(np.abs(self.dataFrame[y_name ].values[i]-normalized_signal_current ))]
        signal_list.append(signal)

    data_integral = pd.DataFrame({'cathodic_signal': signal_list})
    self.dataFrame = self.dataFrame.join(data_integral)
    # print(self.dataFrame.integrated_norm_signal)
    return signal_list




def cathodic_integral(self,  x_name ='measurement_up_potential', y_name = 'measurement_up_current',  lower_pot = -0.4, interval_time = 0.0244):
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
    integral_list = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y_name].values[i]
        potential = self.dataFrame[x_name].values[i]

        integral = current[(potential > lower_pot) & (current > 0)].sum() * interval_time
        integral_list.append(integral)

    data_integral = pd.DataFrame({'integrated_norm_signal': integral_list})
    self.dataFrame = self.dataFrame.join(data_integral)
    # print(self.dataFrame.cathodic_signal)
    return integral_list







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
    smoothen_current_list = []
    for idx, stest in self.dataFrame.iterrows():

        data = pd.Series(stest[column_name])
        data_smoothen = data.rolling(window=window_size, min_periods=1, center=True).mean().values
        # be sure we do not lost any value. Since it must still match up with the other columns.
        if len(data) == len(data_smoothen):
            smoothen_current_list.append(data_smoothen)


    data_smoothen = pd.DataFrame({'smooth_'+column_name: smoothen_current_list})
    self.dataFrame = self.dataFrame.join(data_smoothen)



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
        min_val = self.dataFrame.loc[i, y+'_current_min_pp']

        if min_val == -1:
            current_corr = current - current[np.argmin(abs(potential - non_peak_value))]
        else:
            current_corr = current - min_val


        self.dataFrame.at[i, y] = current_corr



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




def save_raw_data(self, csv_name = 'data.csv', columns=None, header=None):
    """
    method to save desired columns (with desired header names) from the dataframe into a csv file
    :param self:
    :param columns: columns to extract
    :param header: (optional) new header names for extracted columns, order matters
    :return:
    """
    if columns == None:
        columns = ['label', 'measurement_up_current_current_max', 'cathodic_signal', 'weighted_signal',
                   'condition']

    if header == None:
        self.dataFrame.to_csv(self.dataFrame['directory'].values[0] + csv_name, columns=columns)
    else:
        self.dataFrame.to_csv(self.dataFrame['directory'].values[0] + csv_name, columns=columns, header=header)
