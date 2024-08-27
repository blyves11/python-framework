import csv
import serial
import serial.tools.list_ports
import time
import dash
from dash import dcc, html, Output, Input, dash
from serial.serialutil import SerialException  # Import SerialException
from Serial_functions import find_serial_port
import os
import numpy as np

def find_serial_port():
    serial_ports = list(serial.tools.list_ports.comports())
    port = None
    for p in serial_ports:
        print(p.description)
        if "Device" in p.description:
            port = p
            print(f'Using serial port {p.name}')
            return p.name

        elif "CH340" in p.description:
            port = p
            print(f'Using serial port {p.name}')
            return p.name
    print("No port found.")
    return None

direcotry = r'Z:\alex_yves\Experiments_confidential\_electronics_project\240223_test'

external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

app.layout = html.Div([
    dcc.Graph(id='graph-WE_potential'),
    dcc.Graph(id='graph-CE_potential'),
    dcc.Interval(
        id='interval-update',
        interval=100,
        n_intervals=0
    ),
])

t_values = []
WE_potential_values = []
CE_potential_values = []

stop_application = False  # Flag to stop application

@app.callback(
    [Output('graph-WE_potential', 'figure'), Output('graph-CE_potential', 'figure')],
    [Input('interval-update', 'n_intervals')]
)
def update_graph(n):

    global t_values, WE_potential_values, CE_potential_values, stop_application

    if stop_application:
        print("Encountered 'end of protocol'. Exiting application.")
        return dash.no_update, dash.no_update  # Returning dash.no_update to stop further updates

    try:
        with serial.Serial(port_name, 115200, timeout=2) as serial_port:
            line = serial_port.readline().decode('utf-8').strip()

            if "end of protocol" in line:
                stop_application = True

            if line.startswith('@'):
                data_values = line.split('\t')
                data_values[0] = data_values[0][1:]

                t_values.append(float(data_values[0]))
                WE_potential_values.append(float(data_values[1]))
                CE_potential_values.append(float(data_values[2]))

    except (UnicodeDecodeError, NameError, SerialException):  # Catch SerialException
        pass

    print(line)
    print(stop_application)
    fig_WE_potential = {
        'data': [
            {'x': t_values, 'y': WE_potential_values, 'type': 'line', 'name': 'WE Potential'},
        ],
        'layout': {
            'title': 'WE Potential vs Time',
            'xaxis': {'title': 'Time'},
            'yaxis': {'title': 'WE Potential'}
        }
    }

    fig_CE_potential = {
        'data': [
            {'x': t_values, 'y': CE_potential_values, 'type': 'line', 'name': 'CE Potential'},
        ],
        'layout': {
            'title': 'CE Potential vs Time',
            'xaxis': {'title': 'Time'},
            'yaxis': {'title': 'CE Potential'}
        }
    }

    return fig_WE_potential, fig_CE_potential

if __name__ == "__main__":

    port_name = find_serial_port()
    if port_name is not None:
        app.run_server(debug=True)




#print("here")
#t_array = np.array(t_values)
#WE_potential_array = np.array(WE_potential_values)
#CE_potential_array = np.array(CE_potential_values)
#
## Stack arrays as columns
#data_array = np.column_stack((t_array, WE_potential_array, CE_potential_array))
#
#header = 'Time[ms]\tWE.Potential[mV]\tWE.Current[nA]\tSequence_id'
#
#
#np.savetxt(direcotry + 'data.txt', data_array, delimiter = '\t', header = header)
#t_values = []
#WE_potential_values = []
#CE_potential_values = []
#

chat gpt question:


User
i have the following python code that uses dash to do live plotting from a serial port

import serial
import threading
import dash
from dash import dcc, html, Output, Input
from dash.exceptions import PreventUpdate

# Initialize the Dash app
app = dash.Dash(__name__)

# Define the layout
app.layout = html.Div([
    dcc.Graph(id='graph'),
    dcc.Interval(id='interval', interval=1000, n_intervals=0)
])

# Global variable for data
data = []

# Function to read serial data
def read_serial():
    global data
    with serial.Serial('COM3', 9600) as ser:
        while True:
            line = ser.readline().strip().decode()
            if line:
                data.append(line)

# Function to update the graph
def update_graph(interval):
    global data
    if interval > 0:
        return {'data': [{'x': list(range(len(data))), 'y': data, 'type': 'line'}]}
    raise PreventUpdate

# Callback to update the graph
@app.callback(Output('graph', 'figure'), [Input('interval', 'n_intervals')])
def update(interval):
    t = threading.Thread(target=read_serial)
    t.start()
    return update_graph(interval)

# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)

can you adjust it such that the plotted data is parsed in the following way

if line.startswith('@'):
    data_values = line.split('\t')
    data_values[0] = data_values[0][1:]

    t_values.append(float(data_values[0]))
    WE_potential_values.append(float(data_values[1]))
    CE_potential_values.append(float(data_values[2]))

the live plotting should have the following format:

app.layout = html.Div([
    dcc.Graph(id='graph-WE_potential'),
    dcc.Graph(id='graph-CE_potential'),
    dcc.Interval(
        id='interval-update',
        interval=100,
        n_intervals=0
    ),
])


and update graph should return the parsed parsed data correctly:

fig_WE_potential = {
    'data': [
        {'x': t_values, 'y': WE_potential_values, 'type': 'line', 'name': 'WE Potential'},
    ],
    'layout': {
        'title': 'WE Potential vs Time',
        'xaxis': {'title': 'Time'},
        'yaxis': {'title': 'WE Potential'}
    }
}

fig_CE_potential = {
    'data': [
        {'x': t_values, 'y': CE_potential_values, 'type': 'line', 'name': 'CE Potential'},
    ],
    'layout': {
        'title': 'CE Potential vs Time',
        'xaxis': {'title': 'Time'},
        'yaxis': {'title': 'CE Potential'}
    }
}





working but not complete:
import serial
import threading
import dash
from dash import dcc, html, Output, Input
from dash.exceptions import PreventUpdate
from Serial_functions import find_serial_port

port_name = find_serial_port()
# Initialize the Dash app
app = dash.Dash(__name__)

# Define the layout
app.layout = html.Div([
    dcc.Graph(id='graph'),
    dcc.Interval(id='interval', interval=1000, n_intervals=0)
])

# Global variable for data
data = []

# Function to read serial data
def read_serial():
    global data
    with serial.Serial(port_name, 9600) as ser:
        while True:
            line = ser.readline().strip().decode()
            if line:
                data.append(line)

# Function to update the graph
def update_graph(interval):
    global data

    if interval > 0:
        return {'data': [{'x': list(range(len(data))), 'y': data, 'type': 'line'}]}
    raise PreventUpdate

# Callback to update the graph
@app.callback(Output('graph', 'figure'), [Input('interval', 'n_intervals')])
def update(interval):
    t = threading.Thread(target=read_serial)
    t.start()
    return update_graph(interval)

# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)

