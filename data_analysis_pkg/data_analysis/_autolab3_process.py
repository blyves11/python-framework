import sys
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
import scipy
from .objectives import f1, f2, f3, f12, f23, f123, objective, exp_only, gauss
import warnings
import os
from scipy.signal import butter, filtfilt
#from sklearn.preprocessing import StandardScaler


# =============================================================================
# Processing functions
# =============================================================================


def data_processing(self, window_size=15, cutoff =0.3, cutoff_evaluate = '', r=0.1, lower_pot = -0.4, interval_time = 0.0244, threshold=0,
                    standard_cathodic_background_potential = -0.38, normalized_signal_current = 0.05, LOD_fit_args = [0,1], enable_linear_substraction = False, pot_low  = 0.05):
    """
    Preprocesses data by calling smoothen_data, adjust_for_local_min, and normalize, sequentially.
    Then computes the anodic, cathodic, and weighted signal for all data.
    Note that all non-peak values are set to zero.
    The mean, median, std, and CV for anodic, cathodic, and weighted signal are summarized by condition
    :param self:
    :param window_size: window size for smoothen_data function
    :param cutoff: cutoff potential for finding anodic peak_used for adjusting the curve to local min
    :param cutoff_evaluate: if there should be a different cutoff for adjusting the curve to local and for evaluating the peak at the cuttof for evaluating here
    :param r: weight factor when computing weighted signal, r is the weight of the cathodic signal
    :param lower_pot: lower potential boundary when integrating for cathodic signal
    :param interval_time: interval time constant to take into account autolab protocol, to be adjusted if parameters of CV scan are changed.
    :return:
    """

    #sorting data according to concentration
    self.dataFrame.sort_values('concentration')

    # preprocessing data
    self.smoothen_data('measurement_up_current', window_size=window_size)
    #self.smoothen_data_butter('smooth_measurement_up_current', window_size=window_size)

    self.adjust_for_local_min(cutoff=cutoff,x = 'measurement_up_potential', y = 'smooth_measurement_up_current')
    #self.adjust_for_local_min2(x = 'measurement_up_potential', y = 'smooth_measurement_up_current')
    #self.pot_shift('smooth_measurement_up_current')
    if enable_linear_substraction:
        linear_substraction(self, pot_low  = pot_low, x = 'measurement_up_potential', y = 'smooth_measurement_up_current')

    self.normalize('smooth_measurement_up_current')

    # computing anodic and cathodic signalst
    if cutoff_evaluate == '':
        cutoff_evaluate = cutoff
    self.find_peak_general(cutoff=cutoff_evaluate, x = 'measurement_up_potential', y = 'smooth_measurement_up_current')

    self.cathodic_integral(x_name = 'measurement_up_potential', y_name = 'normalized_smooth_measurement_up_current',lower_pot=lower_pot, interval_time=interval_time)
    self.cathodic_potential_signal(normalized_signal_current = normalized_signal_current, x_name = 'measurement_up_potential', y_name = 'normalized_smooth_measurement_up_current')


    # if no peaks or negative peaks, set to 0 and overwrite dataframe
    self.dataFrame['measurement_up_current_current_max'] =  self.dataFrame['smooth_measurement_up_current_current_max'].apply(lambda x: 0 if x <= threshold else x)

    #backgroud substraction
    self.dataFrame['cathodic_potential_signal'+'_background_subtracted'] = self.dataFrame['cathodic_potential_signal'] - standard_cathodic_background_potential

    #weighted signal
    self.compute_weighted_signal(column_name_cathodic = 'cathodic_potential_signal_background_subtracted', column_name_anodic='smooth_measurement_up_current_current_max', r=r)


    #caluclate the mean std and cv
    self.determine_mean_std('smooth_measurement_up_current_current_max')
    self.determine_mean_std('integrated_norm_signal')
    self.determine_mean_std('cathodic_potential_signal')
    self.determine_mean_std('cathodic_potential_signal_background_subtracted')
    self.determine_mean_std('weighted_signal')

    self.determine_LOD(data_mean = 'smooth_measurement_up_current_current_max_mean', data_std = 'smooth_measurement_up_current_current_max_std', LOD_fit_args=LOD_fit_args)
    self.determine_LOD(data_mean = 'integrated_norm_signal_mean', data_std = 'integrated_norm_signal_std', LOD_fit_args=LOD_fit_args)
    self.determine_LOD(data_mean = 'cathodic_potential_signal_background_subtracted_mean', data_std = 'cathodic_potential_signal_background_subtracted_std', LOD_fit_args=LOD_fit_args)
    self.determine_LOD(data_mean = 'weighted_signal', data_std = 'weighted_signal_std', LOD_fit_args=LOD_fit_args)



def cathodic_potential_signal(self,normalized_signal_current, x_name = 'measurement_up_potential', y_name = 'normalized_smooth_measurement_up_current'):
    """
    Finds the cathodic signal potential for each entry in the dataframe. The potential at which a certain (normalized) current is reached.
    It returns the values and makes a new entry in the dataframe under 'cathodic_potential_signal'
    It findinds finding the x axis value at which the the y axis has the value normalized_signal_current

    :param normalized_signal_current: float
        The normalized current at which the potential is evaluated

    :param x_name: str, optional
        The column name for the x-axis data. Defaults to  'measurement_up_potential'.

    :param y_name: str, optional
        The column name for the y-axis data. Defaults to 'normalized_smooth_measurement_up_current'

    :return signal_list: list
        A list with the potentials representing the cathodic signal. Each entry represents an entry in the dataframe.


    """



    signal_list = []
    for i in range(self.dataFrame.shape[0]):
        signal =self.dataFrame[x_name].values[i][np.argmin(np.abs(self.dataFrame[y_name ].values[i]-normalized_signal_current ))]
        signal_list.append(signal)

    data_integral = pd.DataFrame({'cathodic_potential_signal': signal_list})
    self.dataFrame = self.dataFrame.join(data_integral)
    # print(self.dataFrame.integrated_norm_signal)
    return signal_list



def cathodic_integral(self,  x_name ='measurement_up_potential', y_name = 'measurement_up_current',  lower_pot = -0.4, interval_time = 0.0244):
    """
    Integrates the normlaized cathodic signal from lower pot to where the current crosses zero
    adjust_for_local_min must be called before calling this function,
    thus in the absence of an anodic peak, current reaches zero at V=0
    Also adds an 'integrated_norm_signal' column in the dataframe with the corresponding values

    :param x_name: str, optional
        The column name for the x-axis data. Defaults to  'measurement_up_potential'.

    :param y_name: str, optional
        The column name for the y-axis data. Defaults to 'measurement_up_current'

    :param lower_pot: float, optional
        The lower potential from which the integration starts. default set to -0.4V, can be adjusted if desired

    :param interval_time: float, optional
        The stepsize in time. Defualt set to 0.0244 should be fixed unless Autolab protocol is changed (especially speed)
        This value could be read out form the dataframe should maybe be changed once.

    :return: integral_list: list
        Returns a list with each entry correpsonding to a row in the dataframe


    """
    integral_list = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y_name].values[i]
        potential = self.dataFrame[x_name].values[i]

        integral = current[(potential > lower_pot) & (current > 0)].sum() * interval_time
        integral_list.append(integral)

    data_integral = pd.DataFrame({'integrated_norm_signal': integral_list})
    self.dataFrame = self.dataFrame.join(data_integral)

    return integral_list



def smoothen_data(self, column_name, window_size=15):
    """
    Smoothen data: By now this is just rolling over the data and averaging each value by the surrounding x values.
    Iterates over full dataFrame.
    It writes a new entry to the dataframe and adds 'smooth_' in front of the column name


    :param column_name : string
        column in the dataframe which will be smoothen.
    :param window_size : int, optional
        defines the averaging window for each value. The default is 15.outtesttesttest


    :return    None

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

    #
    #

def smoothen_data_butter(self, column_name, window_size=15):

    #frequency filter did not really perfomr well
    order = 10
    smoothen_current_list = []
    for idx, stest in self.dataFrame.iterrows():

        data = pd.Series(stest[column_name])

        # Sampling frequency can be estimated as the reciprocal of the time difference between two consecutive data points
        sample_frequency = 1 / (stest['measurement_up_time'][1] - stest['measurement_up_time'][0])

        # Apply the low-pass filter to the current data
        cutoff_frequency = 5  # This is an arbitrary value; it can be adjusted based on the desired level of smoothing

        nyquist = 0.5 * sample_frequency
        normal_cutoff = cutoff_frequency / nyquist
        b, a = butter(order, normal_cutoff, btype='low', analog=False)

        # Apply the filter
        y = filtfilt(b, a, data)
        smoothen_current_list.append(y)

    data_smoothen = pd.DataFrame({'smooth_'+column_name: smoothen_current_list})
    self.dataFrame = self.dataFrame.join(data_smoothen)
    
    

def pad_signal(signal, pad_width, mode='symmetric'):
    return np.pad(signal, pad_width, mode=mode)

def wavelet_denoising(signal, wavelet='bior4.4', level=3, pad_width=20, mode='symmetric',threshold_scaling=2.8):
    
    padded_signal = pad_signal(signal, pad_width=pad_width, mode=mode) # pad the signal at the edges
    
    # Decompose the padded signal using biorthogonal wavelet
    coeffs = pywt.wavedec(padded_signal, wavelet, level=level)
    # Estimate noise level and apply level-dependent thresholding
    denoised_coeffs = []
    for i, coeff in enumerate(coeffs):
        if i == 0:  # Do not threshold the approximation coefficients
            denoised_coeffs.append(coeff)
        else:
            sigma = np.median(np.abs(coeff)) / 0.6745
            scale_factor = threshold_scaling * np.sqrt(2 * np.log(len(coeff)))
            uthresh = sigma * scale_factor / (i + 1)
            if i < level - 1:
                denoised_coeffs.append(pywt.threshold(coeff, value=uthresh, mode='hard')) 
            else:
                denoised_coeffs.append(pywt.threshold(coeff, value=uthresh, mode='soft')) # threshold less aggressively at the first level of detail coefficients
    
    # Reconstruct the signal from the thresholded coefficients
    denoised_padded_signal = pywt.waverec(denoised_coeffs, wavelet)
    
    # Remove padding to restore the original signal length
    denoised_signal = denoised_padded_signal[pad_width:-pad_width]

    return denoised_signal



def smoothen_data_wavelet(self, column_name, wavelet='bior4.4', level=3,pad_width=20, mode='symmetric',threshold_scaling=2.8):
    """
    Perform wavelet denoising on a 1D signal. Perform better on sharper peaks.

    :param column_name : string
        column in the dataframe which will be smoothen.
    :param wavelet : string, optional
        wavelet used to decompose the signal. default to 'bior4.4' as it does not bring in discontinuity
    :param level: int, optional
        number of levels of decomposition. higher level of decomposition produces smoother signal but more attenuation
    :param pad_width: int, optional
        pad length at the edges of the signal to avoid ripples. can be tuned.
    :param mode: string, optional
        mode to pad the signal at the edge. default to symmetric
    :param threshold_scaling: float, optional
        the function implements level-dependent thresholding. detail coefficients at higher levels are thresholded more aggressively.
        increasing this value increases the aggressiveness in smoothening. can be tuned.


    :return    None

    """
    smoothen_current_list = []
    for idx, stest in self.dataFrame.iterrows():
        data = pd.Series(stest[column_name])
        data_smoothen = wavelet_denoising(data)
        if len(data) == len(data_smoothen):
            smoothen_current_list.append(data_smoothen)
    data_smoothen = pd.DataFrame({f'smooth_wavelet_'+column_name: smoothen_current_list})
    self.dataFrame = self.dataFrame.join(data_smoothen)


def adjust_for_local_min(self, cutoff=0.8, non_peak_value=0, x = 'measurement_up_potential', y = 'measurement_up_current'):
    """
    shifts the current of a measurement on the y axis such that there is well defined 0.
    It overwrites the value in the dataframe with the new adjusted data
    It does this by finding the minimum between the anodic peak and the subsequent increase current increase.
    If no anodic peak is found the current value at teh potential non_peak_value is used to be as zero.


    :param cutoff: float, optional
        This parameter is imortant to find the peak. It starts looking for a peak only below cutoff. Defaul is 0.8

    :param non_peak_value: float, optional
        If no peak is found non_peak_value defines the potential at which the current is set to 0


    :param x: str, optional
        The column name for the x-axis data. Defaults to  'measurement_up_potential'.

    :param y: str, optional
        The column name for the y-axis data. Defaults to 'measurement_up_current'

    :returns:
        None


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



def adjust_for_local_min2(self,  non_peak_value=-0.3, x = 'measurement_up_potential', y = 'measurement_up_current'):
    """
    shifts the current of a measurement on the y axis such that there is well defined 0.
    It overwrites the value in the dataframe with the new adjusted data
    It does this by finding the minimum between the anodic peak and the subsequent increase current increase.
    If no anodic peak is found the current value at teh potential non_peak_value is used to be as zero.


    :param cutoff: float, optional
        This parameter is imortant to find the peak. It starts looking for a peak only below cutoff. Defaul is 0.8

    :param non_peak_value: float, optional
        If no peak is found non_peak_value defines the potential at which the current is set to 0


    :param x: str, optional
        The column name for the x-axis data. Defaults to  'measurement_up_potential'.

    :param y: str, optional
        The column name for the y-axis data. Defaults to 'measurement_up_current'

    :returns:
        None


    """



    for i in range(self.dataFrame.shape[0]):

        current = self.dataFrame.loc[i, y]
        potential = self.dataFrame.loc[i, x]

        current_corr = current - current[np.argmin(abs(potential - non_peak_value))]



        self.dataFrame.at[i, y] = current_corr




def pot_shift(self, y = 'measurement_up_current', pot_shift_cur = 0, pot_shift_final_potential = 0):
    """
    shifts the current of a measurement on the x-axis such that all plots have pot_shift_cur at pot_shift_final_potential
    It overwrites the value in the dataframe with the new adjusted data


    :param y: str, optional
        The column name for the y-axis data. Defaults to 'measurement_up_current'



    :param pot_shift_cur: float, optional
        The current at which the potential is found which should be shifeted to

    :param non_peak_value: float, optional
        The potential to which the potential the pot_shift current is shifted


    :returns:
        None


    """

    for i in range(self.dataFrame.shape[0]):
        if y+'_current_min_pp' != -1:
            current = self.dataFrame.loc[i, y]
            potential = self.dataFrame.loc[i, 'measurement_up_potential']
            investigation_potential = potential[potential<self.dataFrame.loc[i,'measurement_up_potential_current_min_pp']-0.05]
            investigation_current = current[potential<self.dataFrame.loc[i,'measurement_up_potential_current_min_pp']-0.05]
            start_potential = investigation_potential[np.argmin(np.abs(investigation_current -pot_shift_cur))]
            delta_pot = start_potential - pot_shift_final_potential

            self.dataFrame.at[i, 'measurement_up_potential'] = potential - delta_pot


def find_peak_general(self, cutoff=0.8,x = 'measurement_up_potential', y = 'measurement_up_current'):
    """
    Finds a peak in data. It finds it finds. Identifies current local maxima (ie current peak) belwo cutoff.
    If the values i to close to the cutoff or to the previous identified maxima it continous searching.
    It also Identifies current local minima post peak. The minimum between the peak and the later increase.
    It adds colums to the dataframe with the the x and y values of the found maxima by adding
    '_current_max' to the end of the column of x and y.

    :param cutoff: float, optional
        This parameter is imortant to find the peak. It starts looking for a peak only below cutoff. Defaul is 0.8

    :param x: str, optional
        The column name for the x-axis data. Defaults to  'measurement_up_potential'.

    :param y: str, optional
        The column name for the y-axis data. Defaults to 'measurement_up_current'


     :notes:
        DataFrame other storage params:
            x + '_current_min_pp': voltage of local minima post peak
            y + '_current_min_pp': currrent at local minima post peak
            y + 'n_cutoff_adjusts': how many cutoff adjusts needed to find local maxima (maybe interesting, yet unknown)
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
                    current_post_peak = current[potential > potential_max_current]
                    potential_post_peak = potential[potential > potential_max_current]
                    potential_min_current_pp = potential_post_peak[current_post_peak.argmin()]
                    current_min_current_pp = current_post_peak[current_post_peak.argmin()]
                    df.loc[idx, x+'_current_min_pp'] = potential_min_current_pp
                    df.loc[idx, y+'_current_min_pp'] = current_min_current_pp

                    break;
            else:
                # Define what should we do if no peak is found
                df.loc[idx, y+'_current_max'] = 0
                df.loc[idx, x+'_current_max'] = 0
                df.loc[idx, x+'_current_min_pp'] = -1
                df.loc[idx, y+'_current_min_pp'] = -1
                df.loc[idx, y+'_cutoff_adjusts'] = n_adjust
                # print('No peak found for {}'.format(stest.label))

                break;

    return

def normalize(self,y = 'measurement_up_current'):
    """
    Nomralizes measurement data to the first value of the measurement.
    It save the noramlized data under a new entry in the dataframe which start with 'normalized_'


    :param y: str, optional
    The column name for the y-axis data. Defaults to 'normalized_smooth_measurement_up_curr
    """


    current_list = []
    for i in range(self.dataFrame.shape[0]):
        current = self.dataFrame[y].values[i]
        current = (current/current[0])
        current_list.append(current)

    data_nomralized = pd.DataFrame({'normalized_'+y: current_list})
    self.dataFrame = self.dataFrame.join(data_nomralized)


def save_raw_data(self, csv_name = 'data.csv', columns=None, header=None, save_dir = ''):
    """
    method to save desired columns (with desired header names) from the dataframe into a csv file

    :param csv_name: string, optional
        Name of the csv document generated

    :param columns: list of strings (optional)
        Colums which should be saved. Defauls is None which makes a default list

    :param header: lsit of strings (optional)
        new header names for extracted columns, order matters

    :return:
    """
    if columns == None:
        columns = ['label', 'measurement_up_current_current_max', 'cathodic_potential_signal', 'weighted_signal',
                   'condition']

    if save_dir == '':
        save_dir = self.dataFrame['directory'].values[0]

    if header == None:
        self.dataFrame.to_csv(os.path.join(save_dir, csv_name), columns=columns)
    else:
        self.dataFrame.to_csv(os.path.join(save_dir, csv_name), columns=columns, header=header)


def determine_mean_std(self, column_name):
    """
    Calculatest the mean, standard deviation and the coeficient of variation for the entries in the column
    The groups are made accoring to the legend_label of the dataframe


    :param column_name: string
        name of the column for which mean and std is calculated


    """




    #caluclate meanm standard deviation and 0 for the different signals
    #iterate trhough conditions: these conditions are not nescessary the conditions but more the labels
    # meaning for example different concentrations are also considered differently



    # prints summary of processed/analyzed data
    print(f'Data analysis summary\n')
    print('_' * 50)

    for cond in self.dataFrame['legend_label'].unique():


        peak_list = np.array(self.dataFrame[self.dataFrame['legend_label'] == cond][[column_name]])
        anodic_mean = np.mean(peak_list)
        anodic_std = np.std(peak_list)
        anodic_cv = anodic_std/anodic_mean
        self.dataFrame.loc[self.dataFrame['legend_label'] == cond, column_name + '_mean'] = anodic_mean
        self.dataFrame.loc[self.dataFrame['legend_label'] == cond, column_name + '_std'] = anodic_std
        self.dataFrame.loc[self.dataFrame['legend_label'] == cond, column_name + '_cv'] =  anodic_cv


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

def compute_weighted_signal(self, column_name_cathodic, column_name_anodic, r):
    """

    Combines the cathodic and the anodic signal with the respecticve weight r
    Adds a column to the dataframe with the result called 'weighted_signal'


    :param column_name_cathodic: string
        colum name of the cathodic signal
    :param column_name_anodic:
        colum name of the anoidc signal
    :param r: float
        weight for combining the two signals


    """


    for cond in self.dataFrame['legend_label'].unique():

        all_peak_list = np.array(self.dataFrame[self.dataFrame['legend_label'] == cond][[column_name_anodic]]).squeeze()
        all_integral_list = np.array(self.dataFrame[self.dataFrame['legend_label'] == cond][[column_name_cathodic]]).squeeze()

        if np.max(all_peak_list) == 0:
            combined_list = r * np.divide(all_integral_list, np.max(all_integral_list))
        else:
            combined_list = r * np.divide(all_integral_list, np.max(all_integral_list)) + \
                            (1 - r) * np.divide(all_peak_list,np.max(all_peak_list))



        self.dataFrame.loc[self.dataFrame['legend_label'] == cond, 'weighted_signal'] = combined_list





def determine_LOD(self,data_mean, data_std, LOD_fit_args=[0,1]):
    """
    Method to determine the LOD according to the value where
    background + 3*standard_devication(backgroudn) intersects a linear fit
    Saves the with in a new dataframe entry: data_mean + '_LOD'


    :param data_mean: string
        Name of the colume with the mean values

    :param data_std: string
        Name of the colume with the std values


    :param LOD_fit_args: list (optional)
        The entries for the concetration that are applied to data_mean that are used for the linear fit

    """



    #make a new colum with LOD
    self.dataFrame[data_mean+'_LOD'] = None


    for condition in self.dataFrame['condition'].unique():

        concentration = self.dataFrame.loc[self.dataFrame['condition'] == condition,'concentration'].unique()
        values = self.dataFrame[data_mean].unique()
        errors = self.dataFrame[data_std].unique()
        if concentration[0] == 0 and len(concentration) >= len(LOD_fit_args):
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", category=scipy.optimize.OptimizeWarning)
                popt, conv = curve_fit(self.lin_fit,np.asarray(concentration[LOD_fit_args]),np.asarray(values[LOD_fit_args]))

            yLOD = values[0]+3*errors[0]
            xLOD = (yLOD - popt[1]) / popt[0]
            print(f'a {popt[0]:.2e}')
            print(f'b {popt[1]:.2e}')
            print(f'yLOD {yLOD:.2e}')
            print(f'xLOD {xLOD:.2e}')

        else:
            print('could not estimate LOD becasue no 0 concentration or not enough concentrations')
            xLOD = 'None'
        #overwrite entries for the current condition with yLOD
        self.dataFrame.loc[self.dataFrame['condition'] == condition, data_mean+'_LOD'] = xLOD

    return


def substract_background(self,data_name):


    #make a new colum with LOD
    self.dataFrame[data_name+'_substracted'] = None

    for condition in self.dataFrame['condition'].unique():

        concentration = self.dataFrame.loc[self.dataFrame['condition'] == condition,'concentration'].unique()
        if concentration[0] == 0:
            background = self.dataFrame[data_name + '_mean'].unique()[0]

            # with warnings.catch_warnings():
            #     warnings.filterwarnings("ignore", category=scipy.optimize.OptimizeWarning)

        self.dataFrame.loc[self.dataFrame['condition'] == condition, data_name+'_substracted'] = self.dataFrame.loc[self.dataFrame['condition'] == condition, data_name] - background






#def find_background(self):
######could be activated again, substracts the background at 0 concentration
### this was never an independent fucniton and has to be adapted before use
# for condition in self.dataFrame['condition'].unique():
#     concentrations = np.array(self.dataFrame[self.dataFrame['legend_label'] == cond][["concentration"]])
#     background = standard_cathodic_background_potential
#     for j, conc in enumerate(concentrations):
#         if conc == 0:
#             background = np.asarray(self.dataFrame[self.dataFrame['legend_label'] == cond][["cathodic_potential_signal"]])[j]
#             break
#         else:
#             background = standard_cathodic_background_potential



def linear_substraction(self, pot_low = 0.05, pot_high = 0.45,x = 'measurement_up_potential', y = 'measurement_up_current',original_bounds = ([0,0], [0.5e-6,0.5e-6])):


    current_linSubstract_list = []
    for idx, stest in self.dataFrame.iterrows():
        current = stest[y]
        potential = stest[x]
        pot_min = stest[x+'_current_min_pp']
        cur_min = stest[y+'_current_min_pp']


        #points for the linerar fit (low is at the lower potential, high is at the higer potential which should be at current minimum)

        if ((pot_min != -1) and (cur_min != -1)):
            pot_high = pot_min



        cur_high = current[np.argmin(np.abs(potential-pot_high))]

        cur_low= current[np.argmin(np.abs(potential-pot_low))]


        p = self.fit_line(pot_low, cur_low, pot_high, cur_high)



        #p, conv = curve_fit(self.lin_fit, [pot_low,pot_high], [cur_low,cur_high])

        # # Unscale the parameters
        # a_unscaled = p[0] * (scaler_y.scale_ / scaler_x.scale_)
        # b_unscaled = scaler_y.mean_ - a_unscaled * scaler_x.mean_

        # Apply the unscaled parameters to your original data
        current_bg_analyzed = self.lin_fit(potential,p[0], p[1]) #a_unscaled, b_unscaled)
        # current_sub_analyzed = current - current_bg_analyzed

        # Assuming 'potential' and 'current' are other data sets you're working with
        current_bg = self.lin_fit(potential,p[0], p[1])# a_unscaled, b_unscaled)
        current_sub = current - current_bg
        current_linSubstract_list.append(current_sub)

        self.dataFrame.at[idx, y] = current_sub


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







def lin_fit(self,x,a,b):
    """returns line following a*x + b

    :param x: float
        data

    :param a: float
        slope

    :param b: float
        y-intersect

    """

    return a * x + b


def fit_line(self,x_min, y_min, x_max, y_max):
    # Calculate the slope (a)
    a = (y_max - y_min) / (x_max - x_min)
    # Calculate the intercept (b)
    b = y_min - a * x_min
    return a, b