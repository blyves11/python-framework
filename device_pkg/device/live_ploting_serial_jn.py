import serial
import threading
import dash
from dash import dcc, html, Output, Input
from Serial_functions import find_serial_port
from serial.serialutil import SerialException
import numpy as np
import webbrowser
import os
import json

# Change directory here:
directory = r'/Users/lenahirzel/Library/CloudStorage/OneDrive-HemetronAG/Dateien von Alex Tanno - HemetronData/Experiments_confidential/Lena Hirzel/251015_LH_check_measuring_on_mac'

# Add measurement info
experiment_settings = {
    "experiment_date": "2025-10-17",
    "operator_name": "Lena",
    "plating_potential_mV": -1200,
    "analyte": "CRP",
    "concentration_ug/ml": 0,
    "AuNP_info": "batch xy ,Ab density xy, vol-ratio x",
    "MP_info": "batch xy, Ab density xy, vol ratio x",
    "KCl_conc_M": 1,
    "KI_conc_M": 1,
    "I2_conc_M": 1,
    "measurement_device": "Device 8",
    "notes": "Testing measurement settings saving"
}

port_name = find_serial_port()  # Get the serial port dynamically
print(f'port_name: {port_name}')

# Initialize the Dash app
app = dash.Dash(__name__)
# Define the layout
app.layout = html.Div(className='row', children=[
    html.H1("Graph"),
    dcc.Dropdown(),
    html.Div(children=[
        dcc.Graph(id="graph1", style={'display': 'inline-block'}),
        dcc.Graph(id="graph2", style={'display': 'inline-block'}),
        #dcc.Graph(id="graph3", style={'display': 'inline-block'}),
        #dcc.Graph(id="graph4", style={'display': 'inline-block'}),

        dcc.Interval(id='interval', interval=1000, n_intervals=0)
    ]),
    html.Button('Stop & Clear', id='stop_button', n_clicks=0)
])

# Global variables
data_lock = threading.Lock()
t_values = []
WE_potential_applied_values = []
WE_current_values = []
WE_potential_values = []
CE_potential_values = []
sequence_id_values = []
t_first_print_values = []
t_calculate_v_DAC_values = []
t_measure_all_values = []
t_set_v_DAC_values = []
t_print_time_values = []
t_measure_i_ADC_values = []
t_print_i_ADC_values = []
t_print_sequence_no_values = []
t_serial_print_values = []
t_storage_values = []
stop_application = False
timestamps = False # Disable if running ADC output data rate higher than 180SPS

def open_browser():
    if not os.environ.get("WERKZEUG_RUN_MAIN"):
        webbrowser.open_new(f"http://localhost:{8050}")

# Function to read serial data
def read_serial():
    global t_values, WE_potential_values, WE_current_values, stop_application, CE_potential_values, sequence_id_values, stop_application

    try:
        with serial.Serial(port_name, 115200, timeout=1, bytesize=serial.EIGHTBITS, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, xonxoff=False, rtscts=False, dsrdtr=False, exclusive=True) as ser:
            ser.reset_input_buffer()
            while not stop_application:
                line = ser.readline().strip().decode()
                print(line)
                if line.startswith('@'):
                    with data_lock:
                        data_values = line[1:].split('\t')
                        t_values.append(float(data_values[0]))
                        WE_potential_applied_values.append(float(data_values[1]))
                        WE_potential_values.append(float(data_values[2]))
                        WE_current_values.append(float(data_values[3]))
                        CE_potential_values.append(float(data_values[4]))
                        sequence_id_values.append(float(data_values[7]))
                        if timestamps:
                            t_first_print_values.append(float(data_values[9]))  ## after printing '@'
                            t_calculate_v_DAC_values.append(float(data_values[10]))  ## after calculating dac voltage
                            t_measure_all_values.append(float(data_values[11]))  ## after voltage_measurement_read_all_channels()
                            t_set_v_DAC_values.append(float(data_values[12]))  ## after set the output voltage for dac
                            t_print_time_values.append(float(data_values[13]))  ## after serial printing the stamp
                            t_measure_i_ADC_values.append(float(data_values[16]))  ## after measuring the WE current
                            t_print_i_ADC_values.append(float(data_values[17]))  ## after printing WE current
                            t_print_sequence_no_values.append(float(data_values[18]))  ## after printing sequence number
                            t_serial_print_values.append(float(data_values[20])) ## after serial printing all values
                            t_storage_values.append(float(data_values[21])) ## after storage
                elif "end of protocol" in line:
                    save_data()
                    stop_application = True

    except (UnicodeDecodeError, NameError, SerialException):
        pass

def save_experiment_settings(settings, folder_path):
    """
    Saves experimental settings as a JSON file in the given folder.
    """
    settings_path = os.path.join(folder_path, "settings.json")
    with open(settings_path, "w") as f:
        json.dump(settings, f, indent=4)
    print(f"Settings saved to {settings_path}")

def create_next_folder(directory):
    # Get list of folders
    folders = [name for name in os.listdir(directory) if os.path.isdir(os.path.join(directory, name))]

    # Filter folders with integer names
    number_folders = [int(name) for name in folders if name.isdigit()]

    if number_folders:
        # Find the highest integer folder name
        next_folder_name = str(max(number_folders) + 1)
    else:
        # If no integer folders exist, create folder with name "1"
        next_folder_name = "1"

    # Create the next folder
    next_folder_path = os.path.join(directory, next_folder_name)
    os.makedirs(next_folder_path)

    return next_folder_path


# Function to save data to a file
def save_data():
    global t_values, WE_potential_values, WE_current_values, stop_application, CE_potential_values, sequence_id_values, directory
    with data_lock:
        if t_values and WE_current_values:

            t_array = np.array(t_values)
            WE_current_values_array = np.array(WE_current_values)
            WE_potential_array = np.array(WE_potential_applied_values)
            sequence_id_values_array = np.array(sequence_id_values)
            CE_potential_values_array = np.array(CE_potential_values)

            # Stack arrays as columns
            data_array = np.column_stack((t_array, WE_potential_array,WE_current_values_array, sequence_id_values_array, CE_potential_values_array ))

            header = 'Time[ms]\tWE.Potential[mV]\tWE.Current[nA]\tSequence_id\tCE.Potential[mV]'

            if os.path.isdir(directory):
                save_directory = create_next_folder(directory)

            else:
                save_directory = create_next_folder(os.getcwd())

            np.savetxt(save_directory + '\CSV.txt', data_array, delimiter='\t', header=header, comments = '')
            save_experiment_settings(experiment_settings, save_directory)

            # timestamp arrays
            if timestamps:
                t_first_print_array = np.array(t_first_print_values)
                t_calculate_v_DAC_array = np.array(t_calculate_v_DAC_values)
                t_measure_all_array = np.array(t_measure_all_values)
                t_set_v_DAC_array = np.array(t_set_v_DAC_values)
                t_print_time_array = np.array(t_print_time_values)
                t_measure_i_ADC_array = np.array(t_measure_i_ADC_values)
                t_print_i_ADC_array = np.array(t_print_i_ADC_values)
                t_print_sequence_no_array = np.array(t_print_sequence_no_values)
                t_serial_print_array = np.array(t_serial_print_values)
                t_storage_array = np.array(t_storage_values)

                # stack timestamp arrays as columns
                timestamp_array = np.column_stack((t_first_print_array,t_calculate_v_DAC_array,t_measure_all_array,t_set_v_DAC_array,t_print_time_array,t_measure_i_ADC_array,t_print_i_ADC_array,t_print_sequence_no_array,t_serial_print_array,t_storage_array))
                header = 'print_@[ms]\tcalc_v[ms]\tmeasure_all[ms]\tset_v[ms]\tprint_t[ms]\tmeasure_i[ms]\tprint_i[ms]\tprint_seq_no[ms]\tserial_print[ms]\tstorage[ms]'
                np.savetxt(save_directory + '\Timestamp.txt', timestamp_array, delimiter='\t', header=header, comments = '')

# Function to update the graph
def update_graph1():
    global t_values, WE_current_values, WE_potential_values
    with data_lock:
        return {
            'data': [
                {'x': t_values, 'y': WE_current_values, 'type': 'line', 'name': 'WE Current'}
            ],
            'layout': {
                'title': 'WE Current vs Time',
                'xaxis': {'title': 'Time [ms]'},
                'yaxis': {'title': 'WE Current [nA]'}
            }
        }
def update_graph2():
    global WE_current_values, WE_potential_values
    with data_lock:
        return {
            'data': [
                {'x': WE_potential_applied_values, 'y': WE_current_values, 'type': 'line', 'name': 'WE Current'}
            ],
            'layout': {
                'title': 'WE Current vs WE Potential',
                'xaxis': {'title': 'WE Potential [mV]', 'range': (-1200, 650), 'autorange': False},
                'yaxis': {'title': 'WE Current [nA]'}
            }
        }

def update_graph3():
    global t_values, WE_current_values, WE_potential_values
    with data_lock:
        return {
            'data': [
                {'x': t_values, 'y': WE_potential_values, 'type': 'line', 'name': 'WE Current'}
            ],
            'layout': {
                'title': 'WE Potential vs Time',
                'xaxis': {'title': 'Time [ms]'},
                'yaxis': {'title': 'WE Potential [mV]'}
            }
        }

def update_graph4():
    global t_values, WE_current_values, WE_potential_values, CE_potential_values
    with data_lock:
        return {
            'data': [
                {'x': t_values, 'y': CE_potential_values, 'type': 'line', 'name': 'CE Current'}
            ],
            'layout': {
                'title': 'CE Potential vs Time',
                'xaxis': {'title': 'Time [ms]'},
                'yaxis': {'title': 'CE Potential [mV]'}
            }
        }

@app.callback(
    Output('stop_button', 'n_clicks'),
    [Input('stop_button', 'n_clicks')])

def clicks(n_clicks):
    global stop_application, t_values, WE_potential_values, WE_current_values, stop_application, CE_potential_values, sequence_id_values, directory
    if n_clicks > 0:
        stop_application = True

        t_values.clear()
        WE_current_values.clear()
        WE_potential_values.clear()
        sequence_id_values.clear()

        t_values = []
        WE_current_values = []
        WE_potential_values = []
        CE_potential_values = []
        sequence_id_values = []

        print(f'stop button clicked n_click value = {n_clicks}')


# Callback to update the graph
@app.callback([Output('graph1', 'figure'), Output('graph2', 'figure')], [Input('interval', 'n_intervals')])
def update(interval):
    t = threading.Thread(target=read_serial)
    t.start()
    return update_graph1(), update_graph2()


# Run the app
if __name__ == '__main__':
    threading.Timer(1, open_browser).start()
    app.run_server(debug=True, port=8050)

