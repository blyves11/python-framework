import os, sys
import numpy as np
import pandas as pd


def add_data(self, label, all_data):
    """checks if there is already a label
    if not a new entry is created
    else the data is added to the entry in the dataframe with that entry

    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param all_data: all the data that is added to the dataframe
    :type all_data: dict


    """
    index = self.dataFrame[self.dataFrame['label'] == label].index

    if len(index) == 0:
        # Wrap each value in all_data in a list and create a DataFrame
        all_data_wrapped = {k: [v] for k, v in all_data.items()}
        new_data_df = pd.DataFrame(all_data_wrapped)
        self.dataFrame = pd.concat([self.dataFrame, new_data_df], ignore_index=True)

    else:
        for key in all_data:
            self.dataFrame.at[index[0], key] = all_data[key]



    # index = self.dataFrame[self.dataFrame['label'] == label].index
    #
    # if len(index) == 0:
    #     self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)
    #
    # else:
    #     for key in all_data:
    #         self.dataFrame[key][index[0]] = all_data[key]
    #



def add_data_dissolution(self,new_directory, new_fname, label, condition = ''):

    data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows = 0)
    if 'System' in data.columns[0]:
        data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows = 1)

    time = data[data.filter(like='Time').columns[0]].values
    current = data[data.filter(like='Current').columns[0]].values


    #seperate up and down


    all_data = {'directory':                new_directory,
                'label':                    label,
                'condition':                condition,
                'dissolution_fname':        new_fname,
                'dissolution_time':         time,
                'dissolution_current':      current
                }

    self.add_data(label,all_data)


def add_direct(self,new_directory,new_fname, label, concentration = '', condition = '', legend_label=''):



    data = pd.read_csv(new_directory + new_fname, delimiter='\t')



    time = data['Time (s)'].values
    # reset time bias
    time_up_meas = time - time[0]
    current_up_meas = data['WE(1).Current (A)'].values
    potential_up_meas = data['WE(1).Potential (V)'].values



    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'legend_label':                 legend_label,
                'measurment_fname':             new_fname,
                'measurement_up_time':          time_up_meas,
                'measurement_up_current':       current_up_meas,
                'measurement_up_potential':     potential_up_meas}

    self.add_data(label, all_data)


def add_cycles(self,new_directory,new_fname, label, concentration = '', condition = '', legend_label=''):

    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'legend_label':                 legend_label,
                'measurment_fname':             new_fname}

    data = pd.read_csv(new_directory + new_fname, delimiter='\t')

    time = data['Time (s)'].values

    # Calculate the difference between successive entries
    data['diff'] = data['WE(1).Potential (V)'].diff()

    # Create a new column to track the phase (increasing or decreasing)
    data['phase'] = 'constant'
    data.loc[data['diff'] > 0, 'phase'] = 'increasing'
    data.loc[data['diff'] < 0, 'phase'] = 'decreasing'

    # Identify where the phase changes
    data['phase_change'] = data['phase'] != data['phase'].shift()

    # Split the dataframe based on phase changes
    groups = data.groupby((data['phase_change']).cumsum())

    # Now, `groups` is a groupby object where each group is a phase (either increasing or decreasing)
    # We can loop through each group and extract the corresponding dataframes
    phases = []
    counter_up = 0
    counter_down = 0
    for _, group in groups:
        phases.append(group)
        if group['phase'].iloc[0] == 'increasing':
            if counter_up == 0:
                all_data['measurement_up_time'] = np.asarray(group['Time (s)'].tolist() - time[0])
                all_data['measurement_up_current'] = np.asarray(group['WE(1).Current (A)'].tolist())
                all_data['measurement_up_potential'] = np.asarray(group['WE(1).Potential (V)'].tolist())
            else:
                all_data['measurement_up_time'+ str(counter_up)] = np.asarray(group['Time (s)'].tolist() - time[0])
                all_data['measurement_up_current'+ str(counter_up)] = np.asarray(group['WE(1).Current (A)'].tolist())
                all_data['measurement_up_potential'+ str(counter_up)] = np.asarray(group['WE(1).Potential (V)'].tolist())
            couter_up = counter_up + 1

        if group['phase'].iloc[0] == 'decreasing':
            if counter_down == 0:
                all_data['measurement_down_time'] = np.asarray(group['Time (s)'].tolist() - time[0])
                all_data['measurement_down_current'] = np.asarray(group['WE(1).Current (A)'].tolist())
                all_data['measurement_down_potential'] = np.asarray(group['WE(1).Potential (V)'].tolist())
            else:
                all_data['measurement_down_time'+ str(counter_down)] = np.asarray(group['Time (s)'].tolist() - time[0])
                all_data['measurement_down_current'+ str(counter_down)] = np.asarray(group['WE(1).Current (A)'].tolist())
                all_data['measurement_down_potential'+ str(counter_down)] = np.asarray(group['WE(1).Potential (V)'].tolist())
            couter_down = counter_down + 1

        self.add_data(label, all_data)




def add_data_measurement(self, new_directory, new_fname, label, concentration = '', condition = '', legend_label='', potential_label = 'WE(1).Potential (V)'):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A condition of this data can be a concentration of a target or another specific condition. It can be used like a label for a group (what is displayed in the plot data).
    :type condition: string
    :param legend_label: A legend_label is the combination of a concentration and condition to differentiate plotted data for multiple concentrations and conditions in one plot.
    :type legend_label: string
    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    


    time = data['Time (s)'].values
    current = data['WE(1).Current (A)'].values
    potential = data[potential_label].values



    # reset time bias
    time = time - time[0]

    #seperate up and down
    direction = np.empty(np.shape(potential))
    direction[0] = 1
    direction[1:] = potential[1:] - potential[:-1]
    potential_up = potential[direction>0]
    potential_down = potential[direction<0]
    current_up = current[direction>0]
    current_down = current[direction<0]
    time_up = time[direction>0]
    time_down = time[direction<0]
    
    #measument and post scan
    potential_up_direction = np.empty(np.shape(potential_up))
    potential_up_direction[0] = 0
    potential_up_direction[1:] = potential_up[1:] - potential_up[:-1]
    try:
        index_turn = np.argwhere(potential_up_direction < 0)[0][0]
    except IndexError:
        index_turn=len(potential_up)

    potential_up_meas = potential_up[:index_turn]
    current_up_meas = current_up[:index_turn]
    time_up_meas = time_up[:index_turn]

    potential_down_direction = np.empty(np.shape(potential_down))
    potential_down_direction[0] = 0
    potential_down_direction[1:] = potential_down[1:] - potential_down[:-1]
    try:
        index_turn = np.argwhere(potential_down_direction > 0)[0][0]
    except IndexError:
        index_turn=len(potential_down)
    # print('index', index_turn)
    # print('len', len(potential_down))

    potential_down_meas = potential_down[:index_turn]
    current_down_meas = current_down[:index_turn]
    time_down_meas = time_down[:index_turn]






    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'legend_label':                 legend_label,
                'measurment_fname':             new_fname,
                'measurement_up_time':          time_up_meas,
                'measurement_up_current':       current_up_meas,
                'measurement_up_potential':     potential_up_meas,
                'measurement_down_time':        time_down_meas,
                'measurement_down_current':     current_down_meas,
                'measurement_down_potential':   potential_down_meas}


    self.add_data(label, all_data)


def add_data_scanDown(self, new_directory, new_fname, label,condition = '',concentration=''):
    """
    Add plating measurement dataa from autlab measurement. 
    Columns names are: [Time (s), WE(1).Potential (V), WE(1).Current (A)]

    Parameters
    ----------
    new_directory : string
        Path to the measurement data.
    new_fname : string
        Filename of measurement data.
    label : string
        label of measurement.
    
    Returns
    -------
    None.

    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    time = data['Time (s)'].values
    current = data['WE(1).Current (A)'].values
    try:
        potential = data['WE(1).Potential (V)'].values
    except KeyError:
        potential = data['Potential applied (V)'].values
    
    # normalize the time:
    time = time - time[0]


    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'scanDown_current':             current,
                'scanDown_time':                time,
                'scanDown_potential':           potential,
                'scanDown_fname':               new_fname}

    self.add_data(label, all_data)



def add_data_plating(self, new_directory, new_fname, label,condition = '',concentration=''):
    """
    Add plating measurement dataa from autlab measurement.
    Columns names are: [Time (s), WE(1).Potential (V), WE(1).Current (A)]

    Parameters
    ----------
    new_directory : string
        Path to the measurement data.
    new_fname : string
        Filename of measurement data.
    label : string
        label of measurement.

    Returns
    -------
    None.

    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    time = data['Time (s)'].values
    current = data['WE(1).Current (A)'].values
    #potential = data['WE(1).Potential (V)'].values

    # normalize the time:
    time = time - time[0]


    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'plating_current':              current,
                'plating_time':                 time,
                'plating_fname':                new_fname}

    self.add_data(label, all_data)


def add_OCP(self, new_directory, new_fname, label,condition = '',concentration=''):


    data = pd.read_csv(new_directory + new_fname, delimiter=';')

    time = data['Time (s)'].values
    time = time - time[0]

    potential = data['WE(1).Potential (V)'].values


    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'OCP_time':                     time,
                'OCP_potential':                potential}

    self.add_data(label, all_data)

def add_data_measurement_device_hashtag(self, new_directory, new_fname, label, concentration='', condition='', legend_label=''):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A condition of this data can be a concentration of a target or another specific condition. It can be used like a label for a group (what is displayed in the plot data).
    :type condition: string
    :param legend_label: A legend_label is the combination of a concentration and condition to differentiate plotted data for multiple concentrations and conditions in one plot.
    :type legend_label: string
    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    IDs = data['Sequence_id '].unique()
    plating_data = data[data['Sequence_id '] == IDs[-2]]
    plating_data.loc[:, '# Time[ms]'] = plating_data['# Time[ms]'] - plating_data['# Time[ms]'].values[0]
    #plating_data['Time[ms]'] = plating_data['Time[ms]'] - plating_data['Time[ms]'].values[0]
    CV_data = data[data['Sequence_id '] == IDs[-1]]
    CV_data.loc[:,'# Time[ms]'] = CV_data['# Time[ms]'] - CV_data['# Time[ms]'].values[0]
    # CV_data['Time[ms]'] = CV_data['Time[ms]'] - CV_data['Time[ms]'].values[0]

    try:
        time = CV_data['# Time[ms]'].values
        potential = CV_data['WE.Potential[mV]'].values * 1e-3 # V
        current = CV_data['WE.Current[nA]'].values * 1e-9 # A
        sequence = data['Sequence_id '].values
        plating_time = plating_data['# Time[ms]'].values * 1e-3 # s
        plating_potential = plating_data['WE.Potential[mV]'].values * 1e-3  # V
        plating_current = plating_data['WE.Current[nA]'].values * 1e-9  # A
    except:
        print('No Standard measurement. -> Columns names differ from [WE.Potential[mV], WE.Current[nA], Sequence_id]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


    all_data = {'directory': new_directory,
                'label': label,
                'concentration': concentration,
                'condition': condition,
                'legend_label': legend_label,
                'measurment_fname': new_fname,
                'measurement_up_time': time,
                'measurement_up_current': current,
                'measurement_up_potential': potential,
                'plating_current': plating_current,
                'plating_time': plating_time,
                'plating_fname': new_fname,

                }

    self.add_data(label, all_data)

# # # # test
def add_data_measurement_device(self, new_directory, new_fname, label, concentration='', condition='', legend_label=''):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A condition of this data can be a concentration of a target or another specific condition. It can be used like a label for a group (what is displayed in the plot data).
    :type condition: string
    :param legend_label: A legend_label is the combination of a concentration and condition to differentiate plotted data for multiple concentrations and conditions in one plot.
    :type legend_label: string
    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    IDs = data['Sequence_id'].unique()
    plating_data = data[data['Sequence_id'] == IDs[-2]]
    plating_data.loc[:, 'Time[ms]'] = plating_data['Time[ms]'] - plating_data['Time[ms]'].values[0]
    #plating_data['Time[ms]'] = plating_data['Time[ms]'] - plating_data['Time[ms]'].values[0]
    CV_data = data[data['Sequence_id'] == IDs[-1]]
    CV_data.loc[:,'Time[ms]'] = CV_data['Time[ms]'] - CV_data['Time[ms]'].values[0]
    # CV_data['Time[ms]'] = CV_data['Time[ms]'] - CV_data['Time[ms]'].values[0]

    try:
        time = CV_data['Time[ms]'].values
        potential = CV_data['WE.Potential[mV]'].values * 1e-3 # V
        current = CV_data['WE.Current[nA]'].values * 1e-9 # A
        sequence = data['Sequence_id'].values
        plating_time = plating_data['Time[ms]'].values * 1e-3 # s
        plating_potential = plating_data['WE.Potential[mV]'].values * 1e-3  # V
        plating_current = plating_data['WE.Current[nA]'].values * 1e-9  # A
    except:
        print('No Standard measurement. -> Columns names differ from [WE.Potential[mV], WE.Current[nA], Sequence_id]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


    all_data = {'directory': new_directory,
                'label': label,
                'concentration': concentration,
                'condition': condition,
                'legend_label': legend_label,
                'measurment_fname': new_fname,
                'measurement_up_time': time,
                'measurement_up_current': current,
                'measurement_up_potential': potential,
                'plating_current': plating_current,
                'plating_time': plating_time,
                'plating_fname': new_fname,

                }

    self.add_data(label, all_data)



def add_data_scanDown_device(self, new_directory, new_fname, label, concentration='', condition='', legend_label=''):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A condition of this data can be a concentration of a target or another specific condition. It can be used like a label for a group (what is displayed in the plot data).
    :type condition: string
    :param legend_label: A legend_label is the combination of a concentration and condition to differentiate plotted data for multiple concentrations and conditions in one plot.
    :type legend_label: string
    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    IDs = data['Sequence_id'].unique()
    scanDown_data = data[data['Sequence_id'] == IDs[0]]
    scanDown_data.loc[:, 'Time[ms]'] = scanDown_data['Time[ms]'] - scanDown_data['Time[ms]'].values[0]


    try:
        time = scanDown_data['Time[ms]'].values
        potential = scanDown_data['WE.Potential[mV]'].values * 1e-3 # V
        current = scanDown_data['WE.Current[nA]'].values * 1e-9 # A

    except:
        print('No Standard measurement. -> Columns names differ from [WE.Potential[mV], WE.Current[nA], Sequence_id]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'scanDown_current':             current,
                'scanDown_time':                time,
                'scanDown_potential':           potential,
                'scanDown_fname':               new_fname}


    self.add_data(label, all_data)



def add_data_impedance(self, new_directory, new_fname, label, concentration = '', condition = '', legend_label=''):

    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    frequency = data['Frequency (Hz)'].values
    Z_1 = data['Z\' (Ω)'].values
    Z_2 = data['-Z\'\' (Ω)'].values
    Z   = data['Z (Ω)'].values
    phase = data['-Phase (°)'].values



    all_data = {'directory':                    new_directory,
                'label':                        label,
                'legend_label':                 legend_label,
                'measurment_fname':             new_fname,
                'concentration':                concentration,
                'condition':                    condition,
                'frequency':                    frequency,
                'Z_1':                          Z_1,
                'Z_2':                          Z_2,
                'Z':                            Z,
                'phase':                        phase}

    self.add_data(label, all_data)




def add_data_measurement_device_philippe(self, new_directory, new_fname, label, concentration='', condition='', legend_label=''):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A condition of this data can be a concentration of a target or another specific condition. It can be used like a label for a group (what is displayed in the plot data).
    :type condition: string
    :param legend_label: A legend_label is the combination of a concentration and condition to differentiate plotted data for multiple concentrations and conditions in one plot.
    :type legend_label: string
    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    IDs = data['Sequence_id '].unique()
    plating_data = data[data['Sequence_id '] == IDs[-2]]
    plating_data.loc[:, '# Time[ms]'] = plating_data['# Time[ms]'] - plating_data['# Time[ms]'].values[0]
    #plating_data['Time[ms]'] = plating_data['Time[ms]'] - plating_data['Time[ms]'].values[0]
    CV_data = data[data['Sequence_id '] == IDs[-1]]
    CV_data.loc[:,'# Time[ms]'] = CV_data['# Time[ms]'] - CV_data['# Time[ms]'].values[0]
    # CV_data['Time[ms]'] = CV_data['Time[ms]'] - CV_data['Time[ms]'].values[0]

    try:
        time = CV_data['# Time[ms]'].values
        potential = CV_data['WE.Potential[mV]'].values * 1e-3 # V
        current = CV_data['WE.Current[nA]'].values * 1e-9 # A
        sequence = data['Sequence_id '].values
        plating_time = plating_data['# Time[ms]'].values * 1e-3 # s
        plating_potential = plating_data['WE.Potential[mV]'].values * 1e-3  # V
        plating_current = plating_data['WE.Current[nA]'].values * 1e-9  # A
    except:
        print('No Standard measurement. -> Columns names differ from [WE.Potential[mV], WE.Current[nA], Sequence_id ]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


    all_data = {'directory': new_directory,
                'label': label,
                'concentration': concentration,
                'condition': condition,
                'legend_label': legend_label,
                'measurment_fname': new_fname,
                'measurement_up_time': time,
                'measurement_up_current': current,
                'measurement_up_potential': potential,
                'plating_current': plating_current,
                'plating_time': plating_time,
                'plating_fname': new_fname,

                }

    self.add_data(label, all_data)