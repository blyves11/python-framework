import os, sys
import numpy as np
import pandas as pd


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


def add_mulitple_measurements(self, path_to_measurements_folders, label_prefix = '', label_postfix = '', concentration=''):
    """
    Add data from multiple measurements (folders) dataframe.

    :param path_to_measurements_folders: path to the measurement folder
    :type path_to_measurements_folders: string
    :param label_prefix: the label of the measurement data will be: label_prefix + measurement_folder_name + label_postfix
    :type label_prefix: string
    :param label_postfix: the label of the measurement data will be: label_prefix + measurement_folder_name + label_postfix
    :type label_postfix: string
    """
    path_to_measurements_folders += '/' if path_to_measurements_folders[-1] != '/' else ''
    measurement_folders = sorted(os.listdir(path_to_measurements_folders))
    for measurement_folder in measurement_folders:
        if os.path.isdir(path_to_measurements_folders + measurement_folder):
            try:
                sys.stdout.write('Adding measurements from {} \n'.format(measurement_folder))
                test_label = label_prefix + measurement_folder + label_postfix
                self.add_data_prescan(path_to_measurements_folders + measurement_folder + '/', next(filter(lambda txt: '(1).txt' in txt, sorted(os.listdir(path_to_measurements_folders + measurement_folder)))), test_label)
                self.add_data_impedance(path_to_measurements_folders + measurement_folder + '/', next(filter(lambda txt: '(4).txt' in txt, sorted(os.listdir(path_to_measurements_folders + measurement_folder)))), test_label)
                self.add_data_measurement(path_to_measurements_folders + measurement_folder + '/', next(filter(lambda txt: '(3).txt' in txt, sorted(os.listdir(path_to_measurements_folders + measurement_folder)))), test_label, concentration)
                try:
                    self.add_data_plating(path_to_measurements_folders + measurement_folder + '/', next(filter(lambda txt: '(5).txt' in txt, sorted(os.listdir(path_to_measurements_folders + measurement_folder)))), test_label)
                except : 
                    print("   -> No Plating data in {} ".format(measurement_folder))
            except:
                print('No measurement data found in {}'.format(measurement_folder))


def add_mulitple_measurements_multi_concentrations(self, path_to_concentration_folders, concentrations = '', label_postfix =""):
    """
    Add data from mulitple measurements of multiple concentrations to dataframe.
    Path structure should look like this:
        path_to_concentration_folders/[concentration_folders]/[measurement_folders]/[measurement_data]
        where:
            - [] indicating multiple folders.


    :param path_to_concentration_folders: path to the different gold concentration folders
    :type path_to_concentration_folders: string
    :param concentration_folders: OPTIONAL. Only go thourgh folders specified in concentration_folders. Go through all folders if no are passed.
    :type concentration_folders: list of strings
    :param label_postfix: OPTIONAL. the label of the measurement data will be: concentration_folder + measurement_folder + label_postfix
    :type label_postfix: string
    """

    if concentrations == '':
        # Go through all folder within that path
        concentration_folders = sorted(os.listdir(path_to_concentration_folders))
    for concentration_folder in concentration_folders:
        if os.path.isdir(path_to_concentration_folders + concentration_folder):
            sys.stdout.write('Adding measurements from {} \n'.format(concentration_folder))
            self.add_mulitple_measurements(path_to_concentration_folders + concentration_folder +'/', label_prefix = concentration_folder, label_postfix = label_postfix, concentration = concentration_folder)


def add_target(self, new_directory, label, parameter_name, parameter_value):

    all_data = {'directory': new_directory,
                'label': label,
                'target_fname': parameter_name,
                'target_quantity': parameter_value,
                # 'target_unit': target_unit
                }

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


def add_gold_concentration(self, new_directory, new_fname, label):

    data = np.loadtxt(new_directory + new_fname, dtype="str", skiprows = 1)

    # target_unit      = data[:,0]
    target_quantity  = float(data[3].split("uM")[0])
    print(target_quantity)

    all_data = {'directory': new_directory,
                'label': label,
                'target_fname': new_fname,
                'target_quantity': target_quantity,
                # 'target_unit': target_unit
                }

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


def add_data_impedance(self, new_directory, new_fname, label, impedance_cutoff = 5e6):
    """

    adds impedance data to the dataframe

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data
    :type label: string
    :param impdance_cutoff: cutoffe above which impedance is considered to be bad (default = 5e-6)
    :type impedance_cutoff: float


    """
    data = np.loadtxt(new_directory + new_fname, skiprows = 1)

    impdance_frequency  = data[:,0]
    impedance_Z_real    = data[:,1]
    impedance_Z_negimag = data[:,2]
    impedance_magnitude = data[:,3]
    impedance_negphase  = data[:,4]


    #cbheck if impedance acceptable
    impedance_acceptable = impedance_magnitude[impdance_frequency == 0.1] <= impedance_cutoff

    all_data = {'directory':                    new_directory,
                'label':                        label,
                'impedance_fname':              new_fname,
                'impdance_frequency':           impdance_frequency,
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


def add_data_measurement(self, new_directory, new_fname, label, concentration = '', condition = '', legend_label=''):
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
    

    try:
        time = data['Time (s)'].values
        current = data['WE(1).Current (A)'].values
        potential = data['WE(1).Potential (V)'].values
    except: 
        print('No Standard measurement. -> Columns names differ from [WE(1).Potential (V), WE(1).Current (A)]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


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
    index_turn = np.argwhere(potential_up_direction < 0)[0][0]

    potential_up_meas = potential_up[:index_turn]
    potential_up_post = potential_up[index_turn:]
    current_up_meas = current_up[:index_turn]
    current_up_post = current_up[index_turn:]
    time_up_meas = time_up[:index_turn]
    time_up_post = time_up[index_turn:]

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
    potential_down_post = potential_down[index_turn:]
    current_down_meas = current_down[:index_turn]
    current_down_post = current_down[index_turn:]
    time_down_meas = time_down[:index_turn]
    time_down_post = time_down[index_turn:]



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
                'measurement_down_potential':   potential_down_meas,
                'postscan_fname':               new_fname,
                'postscan_up_time':             time_up_post,
                'postscan_up_current':          current_up_post,
                'postscan_up_potential':        potential_up_post,
                'postscan_down_time':           time_down_post,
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


def add_data_reference_measurement(self, new_directory, new_fname, label, concentration = '', condition = '', legend_label=''):
    """

    adds reference measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A condition of this data can be a concentration of a tagert or another specific condition. It can be used like a label for a group (what is displayed in the plot data).
    :type condition: string
    :param legend_label: A legend_label is the combination of a concentration and condition to differentiate plotted data for multiple concentrations and conditions in one plot.
    :type legend_label: string
    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')


    try:
        time = data['Time (s)'].values
        current = data['WE(1).Current (A)'].values
        potential = data['WE(1).Potential (V)'].values
    except:
        print('No Standard measurement. -> Columns names differ from [WE(1).Potential (V), WE(1).Current (A)]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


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
    index_turn = np.argwhere(potential_up_direction < 0)[0][0]

    potential_up_meas = potential_up[:index_turn]
    potential_up_post = potential_up[index_turn:]
    current_up_meas = current_up[:index_turn]
    current_up_post = current_up[index_turn:]
    time_up_meas = time_up[:index_turn]
    time_up_post = time_up[index_turn:]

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
    potential_down_post = potential_down[index_turn:]
    current_down_meas = current_down[:index_turn]
    current_down_post = current_down[index_turn:]
    time_down_meas = time_down[:index_turn]
    time_down_post = time_down[index_turn:]



    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'legend_label':                 legend_label,
                'reference_measurment_fname':             new_fname,
                'reference_measurement_up_time':          time_up_meas,
                'reference_measurement_up_current':       current_up_meas,
                'reference_measurement_up_potential':     potential_up_meas,
                'reference_measurement_down_time':        time_down_meas,
                'reference_measurement_down_current':     current_down_meas,
                'reference_measurement_down_potential':   potential_down_meas,
                'reference_postscan_fname':               new_fname,
                'reference_postscan_up_time':             time_up_post,
                'reference_postscan_up_current':          current_up_post,
                'reference_postscan_up_potential':        potential_up_post,
                'reference_postscan_down_time':           time_down_post,
                'reference_postscan_down_current':        current_down_post,
                'reference_postscan_down_potential':      potential_down_post}


    index = self.dataFrame[self.dataFrame['label'] == label].index

    if len(index) == 0:
        self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

    else:
        for key in all_data:
            # if key == 'label' or 'directory':
            #     continue
            # else:
            self.dataFrame[key][index[0]] = all_data[key]









def add_data_measurement_switches(self, new_directory, new_fname, label):
    """

    adds measurement data to the dataframe
    new implementation: Scans going up and down will be separated in up and down parts where they change
    the direction from up to down or vice versa and these parts are saved in a list. If the data values are increasing/decreasing all the time, but going into the other
    direction for just one step, these outliers will be ignored.

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_fname: name of the saved data
    :type new_fname: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A codition of this data can be a concentration of a taget or anothe specific condition. It can be used liek a label for a group (what is displayed in the plot data).
    :type condition: string

    """
    data = pd.read_csv(new_directory + new_fname, delimiter='\t')

    try:
        time = data['Time (s)'].values
        current = data['WE(1).Current (A)'].values
        potential = data['WE(1).Potential (V)'].values
    except:
        print('No Standard measurement. -> Columns names differ from [WE(1).Potential (V), WE(1).Current (A)]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label)
        return

    # reset time bias
    time = time - time[0]

    # separate up and down
    # get direction of potential
    direction = potential[1:] - potential[:-1]
    # determine if potential increases
    up = np.empty(len(potential),dtype=np.bool)
    up[1:] = direction >= 0
    up[0] = up[1]
    # determine locations of direction switches
    switches = up[1:] != up[:-1]
    # determine locations where there are two consecutive switches
    double_switches = np.argwhere(switches[1:] & switches[:-1])
    # ignore double switches
    up[double_switches+1] = up[double_switches]
    # determine locations of actual switches
    switches = up[1:] != up[:-1]
    index_switches = np.argwhere(switches).flatten()
    # separate data into up and down segments
    potential_segments = np.split(potential, index_switches)
    current_segments = np.split(current, index_switches)
    time_segments = np.split(time, index_switches)

    # read out measurement and postscan
    potential_up_meas = potential_segments[0]
    potential_up_post = np.concatenate(potential_segments[1:])
    current_up_meas = current_segments[0]
    current_up_post = np.concatenate(current_segments[1:])
    time_up_meas = time_segments[0]
    time_up_post = np.concatenate(time_segments[1:])

    potential_down_meas = potential_segments[1]
    potential_down_post = np.concatenate(potential_segments[2:])
    current_down_meas = current_segments[1]
    current_down_post = np.concatenate(current_segments[2:])
    time_down_meas = time_segments[1]
    time_down_post = np.concatenate(time_segments[2:])

    all_data = {'directory': new_directory,
                'label': label,
                'measurment_fname': new_fname,
                'measurement_up_time': time_up_meas,
                'measurement_up_current': current_up_meas,
                'measurement_up_potential': potential_up_meas,
                'measurement_down_time': time_down_meas,
                'measurement_down_current': current_down_meas,
                'measurement_down_potential': potential_down_meas,
                'postscan_fname': new_fname,
                'postscan_up_time': time_up_post,
                'postscan_up_current': current_up_post,
                'postscan_up_potential': potential_up_post,
                'postscan_down_time': time_down_post,
                'postscan_down_current': current_down_post,
                'postscan_down_potential': potential_down_post}

    index = self.dataFrame[self.dataFrame['label'] == label].index

    if len(index) == 0:
        self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

    else:
        for key in all_data:
            # if key == 'label' or 'directory':
            #     continue
            # else:
            self.dataFrame[key][index[0]] = all_data[key]


def add_data_measurement_sqv(self, new_directory, new_fname, label, concentration = '', condition = ''):
    """

    adds measurement data to the dataframe
    Voltammetry Technique: SquareWave Voltammetry

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A codition of this data can be a concentration of a taget or anothe specific condition. It can be used liek a label for a group (what is displayed in the plot data).
    :type condition: string

    """

    data = pd.read_csv(new_directory + new_fname, delimiter='\t')
    
    potential = data['WE(1).Forward.Potential (V)'].values
    current = data['WE(1).δ.Current (A)'].values
    time = data['Forward.Time (s)'].values
    


    all_data = {
        'directory':                    new_directory,
        'label':                        label,
        'concentration':                concentration,
        'condition':                    condition,
        'measurment_fname':             new_fname,
        'measurement_up_time':          time,
        'measurement_up_current':       current,
        'measurement_up_potential':     potential,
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


def add_data_OCP(self, new_directory, label, fname_first, fname_second=''):
    """
    add OCP data to the dataframe

    :param new_directory: directory where the data is saved
    :param label: label for the data
    :param fname_first: filename of the first OCP measurement
    :param fname_second: filename of the second OCP measurement
    """

    data_first = pd.read_csv(new_directory + fname_first, delimiter='\t', skiprows=0)

    value_first = data_first['OCP value (V)'].values[0]
    potential_first = data_first['WE(1).Potential (V)'].values
    time_first = data_first['Time (s)'].values

    # reset time bias
    time_first = time_first - time_first[0]

    if fname_second != '':
        data_second = pd.read_csv(new_directory + fname_second, delimiter='\t', skiprows=0)

        value_second = data_second['OCP value (V)'].values[0]
        potential_second = data_second['WE(1).Potential (V)'].values
        time_second = data_second['Time (s)'].values

        # reset time bias
        time_second = time_second - time_second[0]
    else:
        value_second = []
        potential_second = []
        time_second = []


    all_data = {'directory': new_directory,
                'label': label,
                'OCP_fname_first': fname_first,
                'OCP_time_first': time_first,
                'OCP_potential_first': potential_first,
                'OCP_value_first': value_first,
                'OCP_fname_second': fname_second,
                'OCP_time_second': time_second,
                'OCP_potential_second': potential_second,
                'OCP_value_second': value_second}

    index = self.dataFrame[self.dataFrame['label'] == label].index

    if len(index) == 0:
        self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

    else:
        for key in all_data:
            self.dataFrame[key][index[0]] = all_data[key]


def add_data_prescan(self,new_directory, new_fname, label):
    """

    adds prescan data
    not very celan implemented be aware of possible problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A codition of this data can be a concentration of a taget or anothe specific condition. It can be used liek a label for a group (what is displayed in the plot data).
    :type condition: string

    """

    data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows = 0)
    if 'System' in data.columns[0]:
        data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows = 1)

    potential = data[data.filter(like='Potential').columns[0]].values 
    current = data[data.filter(like='Current').columns[0]].values
    time = data[data.filter(like='Time').columns[0]].values
   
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

    all_data = {'directory':                new_directory,
                'label':                    label,
                'prescan_fname':            new_fname,
                'prescan_up_time':          time_up,
                'prescan_up_current':       current_up,
                'prescan_up_potential':     potential_up,
                'prescan_down_time':        time_down,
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


def add_data_prescan_galv(self, new_directory, new_fname, label):
    """

    adds data for the galvanostatic prescan (current instead of potential scanned) to the dataframe

    :param new_directory: directory where the data is saved
    :param new_fname: filename of the saved data
    :param label: label for the data

    """

    data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows=0)
    if 'System' in data.columns[0]:
        data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows=1)

    potential = data[data.filter(like='Potential').columns[0]].values
    current = data[data.filter(like='Current').columns[0]].values

    # separate up and down
    # get direction of the current
    direction = current[1:] - current[:-1]
    # determine if current increases
    up = np.empty(len(current), dtype=np.bool)
    up[1:] = direction >= 0
    up[0] = up[1]
    # determine locations of direction switches
    switches = up[1:] != up[:-1]
    # determine locations where there are two consecutive switches
    double_switches = np.argwhere(switches[1:] & switches[:-1])
    # ignore double switches
    up[double_switches + 1] = up[double_switches]
    # determine locations of actual switches
    switches = up[1:] != up[:-1]
    index_switches = np.argwhere(switches).flatten()
    # separate data into up and down segments
    potential_segments = np.split(potential, index_switches)
    current_segments = np.split(current, index_switches)

    # read out measurement and postscan
    potential_up = potential_segments[0]
    current_up = current_segments[0]

    if len(potential_segments) > 1:
        potential_down = potential_segments[1]
        current_down = current_segments[1]
    else:
        potential_down = []
        current_down = []

    all_data = {'directory': new_directory,
                'label': label,
                'prescan_fname': new_fname,
                'prescan_up_time': [],
                'prescan_up_current': current_up,
                'prescan_up_potential': potential_up,
                'prescan_down_time': [],
                'prescan_down_current': current_down,
                'prescan_down_potential': potential_down,
                'prescan_current': current,
                'prescan_potential': potential}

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


def add_data_prescan_switches(self, new_directory, new_fname, label):
    """

    adds data for the galvanostatic prescan (current instead of potential scanned) to the dataframe

    :param new_directory: directory where the data is saved
    :param new_fname: filename of the saved data
    :param label: label for the data

    """

    data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows=0)
    if 'System' in data.columns[0]:
        data = pd.read_csv(new_directory + new_fname, delimiter='\t', skiprows=1)

    potential = data[data.filter(like='Potential').columns[0]].values
    current = data[data.filter(like='Current').columns[0]].values

    # separate up and down
    # get direction of the current
    direction = potential[1:] - potential[:-1]
    # determine if current increases
    up = np.empty(len(potential), dtype=np.bool)
    up[1:] = direction >= 0
    up[0] = up[1]
    # determine locations of direction switches
    switches = up[1:] != up[:-1]
    # determine locations where there are two consecutive switches
    double_switches = np.argwhere(switches[1:] & switches[:-1])
    # ignore double switches
    up[double_switches + 1] = up[double_switches]
    # determine locations of actual switches
    switches = up[1:] != up[:-1]
    index_switches = np.argwhere(switches).flatten()
    # separate data into up and down segments
    potential_segments = np.split(potential, index_switches)
    current_segments = np.split(current, index_switches)

    # read out measurement and postscan
    potential_up = potential_segments[0]
    current_up = current_segments[0]

    if len(potential_segments) > 1:
        potential_down = potential_segments[1]
        current_down = current_segments[1]
    else:
        potential_down = []
        current_down = []

    all_data = {'directory': new_directory,
                'label': label,
                'prescan_fname': new_fname,
                'prescan_up_time': [],
                'prescan_up_current': current_up,
                'prescan_up_potential': potential_up,
                'prescan_down_time': [],
                'prescan_down_current': current_down,
                'prescan_down_potential': potential_down,
                'prescan_current': current,
                'prescan_potential': potential}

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


def add_data_plating(self, new_directory, new_fname, label,condition = ''):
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
    
    plating_data = {
        #'plating_potential': potential,
        'plating_current': current,
        'plating_time': time,
        'plating_fname': new_fname,
        }
    
    index = self.dataFrame[self.dataFrame['directory'] == new_directory].index
    
    if len(index) == 0:
        plating_data['directory'] = new_directory
        plating_data['label'] = label
        plating_data['condition'] = condition
        self.dataFrame = self.dataFrame.append(plating_data, ignore_index=True)
    else:
        for key in plating_data:
            self.dataFrame[key][index[0]] = plating_data[key]


def add_data_plating_galv(self, new_directory, fname_data, fname_potential, label):
    """
    Add plating measurement data from autolab measurement.
    Column names for the plating measurement data are: [Time (s), WE(1).Potential (V), WE(1).Current (A)]
    Column name for the plating potential data is: plating potential (V)

    Parameters
    ----------
    new_directory : string
        Path to the measurement data.
    fname_data : string
        Filename of measurement data.
    fname_potential: string
        Filename of the plating potential.
    label : string
        label of measurement.

    Returns
    -------
    None.

    """
    data = pd.read_csv(new_directory + fname_data, delimiter='\t')
    time = data['Time (s)'].values
    current = data['WE(1).Current (A)'].values

    data_pot = pd.read_csv(new_directory + fname_potential, delimiter='\t')
    potential = data_pot['plating potential (V)'].values
    # potential = data_pot['Last array item'].values

    # normalize the time:
    time = time - time[0]

    plating_data = {
        'plating_potential': potential,
        'plating_current': current,
        'plating_time': time,
        'plating_fname': fname_data,
    }

    index = self.dataFrame[self.dataFrame['directory'] == new_directory].index

    if len(index) == 0:
        plating_data['directory'] = new_directory
        plating_data['label'] = label
        self.dataFrame = self.dataFrame.append(plating_data, ignore_index=True)
    else:
        for key in plating_data:
            self.dataFrame[key][index[0]] = plating_data[key]


def add_plating_potential(self, new_directory, fname_potential, label):
    """
    Add plating potential from autolab measurement.
    :param new_directory: Path to the measurement data.
    :param fname_potential: File name of the plating potential.
    :param label: Label of measurement.
    """
    data_pot = pd.read_csv(new_directory + fname_potential, delimiter='\t')
    potential = data_pot['plating potential (V)'].values

    plating_data = {
        'plating_potential': potential
    }

    index = self.dataFrame[self.dataFrame['directory'] == new_directory].index

    if len(index) == 0:
        plating_data['directory'] = new_directory
        plating_data['label'] = label
        self.dataFrame = self.dataFrame.append(plating_data, ignore_index=True)
    else:
        for key in plating_data:
            self.dataFrame[key][index[0]] = plating_data[key]


def add_data_measurement_TIM(self, new_directory, new_fname, label, concentration=''):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string


    """
    prescan="measurement(1).txt"
    downscan="measurement(2).txt"
    plating ="measurement(3).txt"
    upscan="measurement(4).txt"
    data_prescan = pd.read_csv(new_directory + prescan, delimiter='\t')
    data_downscan = pd.read_csv(new_directory + downscan, delimiter='\t')
    data_plating = pd.read_csv(new_directory + plating, delimiter='\t')
    data_upscan = pd.read_csv(new_directory + upscan, delimiter='\t')



    time = data_upscan['Time (s)'].values
    current = data_upscan['WE(1).Current (A)'].values
    potential = data_upscan['WE(1).Potential (V)'].values
    prescan_time = data_prescan['Time (s)'].values
    prescan_current = data_prescan['WE(1).Current (A)'].values
    prescan_potential = data_prescan['WE(1).Potential (V)'].values
    downscan_time = data_downscan['Time (s)'].values
    downscan_current = data_downscan['WE(1).Current (A)'].values
    downscan_potential = data_downscan['WE(1).Potential (V)'].values
    plating_time = data_plating['Time (s)'].values
    plating_potential=np.full(plating_time.shape,-1.2)
    plating_current = data_plating['WE(1).Current (A)'].values
    full_current=np.concatenate((prescan_current,downscan_current,plating_current,current))
    full_time=np.concatenate((prescan_time,downscan_time,plating_time,time))
    full_potential=np.concatenate((prescan_potential,downscan_potential,plating_potential,potential))

    prescan_max_current=np.max(prescan_current)
    cutoff_current=np.max(current)






    all_data = {'directory': new_directory,
                'label': label,
                'concentration': concentration,
                'measurment_fname': new_fname,
                'measurement_up_time': time,
                'measurement_up_current': current,
                'measurement_up_potential': potential,
                'full_current':full_current,
                'full_time':full_time,
                'full_potential':full_potential,
                'max_prescan':prescan_max_current,
                'cutoff_current':cutoff_current}


    index = self.dataFrame[self.dataFrame['label'] == label].index

    if len(index) == 0:
        self.dataFrame = self.dataFrame.append(all_data, ignore_index=True)

    else:
        for key in all_data:
            # if key == 'label' or 'directory':
            #     continue
            # else:
            self.dataFrame[key][index[0]] = all_data[key]

def add_data_measurement_full_current(self, new_directory, new_fname, label, concentration = '', condition = ''):
    """

    adds measurement data to the dataframe
    not clean implementation be aware that there could be problems

    :param new_directory: directory where the data is saved
    :type new_directory: string
    :param new_filename: name of the saved data
    :type new_filename: string
    :param label: label for the data this is specific for each measurement. But the same for different parts of a measurement (dissultion, plating, measurment)
    :type label: string
    :param condition: A codition of this data can be a concentration of a taget or anothe specific condition. It can be used liek a label for a group (what is displayed in the plot data).
    :type condition: string

    """
    up_data = pd.read_csv(new_directory +'measurement(3).txt', delimiter='\t')
    plating_data = pd.read_csv(new_directory + 'measurement(2).txt', delimiter='\t')
    prescan_data = pd.read_csv(new_directory + 'measurement(1).txt', delimiter='\t')





    try:
        time = up_data['Time (s)'].values
        current = up_data['WE(1).Current (A)'].values
        potential = up_data['WE(1).Potential (V)'].values
        prescan_time=prescan_data['Time (s)'].values
        prescan_current=prescan_data['WE(1).Current (A)'].values
        prescan_potential=prescan_data['WE(1).Potential (V)'].values
        plating_current=plating_data['WE(1).Current (A)'].values
        plating_time=plating_data['Time (s)'].values
        full_current = np.concatenate((prescan_current, plating_current, current))
        full_time = np.concatenate((prescan_time, plating_time, time))
    except:
        print('No Standard measurement. -> Columns names differ from [WE(1).Potential (V), WE(1).Current (A)]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return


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
    index_turn = np.argwhere(potential_up_direction < 0)[0][0]

    potential_up_meas = potential_up[:index_turn]
    potential_up_post = potential_up[index_turn:]
    current_up_meas = current_up[:index_turn]
    current_up_post = current_up[index_turn:]
    time_up_meas = time_up[:index_turn]
    time_up_post = time_up[index_turn:]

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
    potential_down_post = potential_down[index_turn:]
    current_down_meas = current_down[:index_turn]
    current_down_post = current_down[index_turn:]
    time_down_meas = time_down[:index_turn]
    time_down_post = time_down[index_turn:]



    all_data = {'directory':                    new_directory,
                'label':                        label,
                'concentration':                concentration,
                'condition':                    condition,
                'measurment_fname':             new_fname,
                'measurement_up_time':          time_up_meas,
                'measurement_up_current':       current_up_meas,
                'measurement_up_potential':     potential_up_meas,
                'measurement_down_time':        time_down_meas,
                'measurement_down_current':     current_down_meas,
                'measurement_down_potential':   potential_down_meas,
                'postscan_fname':               new_fname,
                'postscan_up_time':             time_up_post,
                'postscan_up_current':          current_up_post,
                'postscan_up_potential':        potential_up_post,
                'postscan_down_time':           time_down_post,
                'postscan_down_current':        current_down_post,
                'postscan_down_potential':      potential_down_post,
                'full_current': full_current,
                'full_time': full_time,


                'prescan_potential': prescan_potential,
                'prescan_current': prescan_current,
                'prescan_time':prescan_time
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


#%%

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
    IDs = data['Sequence_id '].unique()
    plating_data = data[data['Sequence_id '] == IDs[-2]]
    plating_data['Time[ms]'] = plating_data['Time[ms]'] - plating_data['Time[ms]'].values[0]
    CV_data = data[data['Sequence_id '] == IDs[-1]]
    CV_data['Time[ms]'] = CV_data['Time[ms]'] - CV_data['Time[ms]'].values[0]

    try:
        time = CV_data['Time[ms]'].values
        potential = CV_data['WE.Potential[mV]'].values * 1e-3 # V
        current = CV_data['WE.Current[nA]'].values * 1e-9 # A
        sequence = data['Sequence_id '].values
        plating_time = plating_data['Time[ms]'].values * 1e-3 # s
        plating_potential = plating_data['WE.Potential[mV]'].values * 1e-3  # V
        plating_current = plating_data['WE.Current[nA]'].values * 1e-9  # A
    except:
        print('No Standard measurement. -> Columns names differ from [WE.Potential[mV], WE.Current[nA], Sequence_id ]')
        print('Try to import from add_data_measurement_sqv')
        self.add_data_measurement_sqv(new_directory, new_fname, label, concentration)
        return

    #print(data)
    #print(IDs)
    #print(time)
    #print(current)
    #print(potential)
    #print(sequence)
    #print(plating_data)
    #print(CV_data)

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
                #'measurement_up_time': time_up_meas,
                #'measurement_up_current': current_up_meas,
                #'measurement_up_potential': potential_up_meas,
                #'measurement_down_time': time_down_meas,
                #'measurement_down_current': current_down_meas,
                #'measurement_down_potential': potential_down_meas,
                #'postscan_fname': new_fname,
                #'postscan_up_time': time_up_post,
                #'postscan_up_current': current_up_post,
                #'postscan_up_potential': potential_up_post,
                #'postscan_down_time': time_down_post,
                #'postscan_down_current': current_down_post,
                #'postscan_down_potential': potential_down_post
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