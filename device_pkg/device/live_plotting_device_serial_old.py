import csv
import serial
import serial.tools.list_ports
import time
import dash
from dash import dcc, html, Output, Input, dash
from serial.serialutil import SerialException  # Import SerialException
from Serial_functions import find_serial_port
import os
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

@app.callback(
    [Output('graph-WE_potential', 'figure'), Output('graph-CE_potential', 'figure')],
    [Input('interval-update', 'n_intervals')]
)
def update_graph(n):
    global t_values, WE_potential_values, CE_potential_values

    try:
        with serial.Serial(port_name, 115200, timeout=2) as serial_port:
            line = serial_port.readline().decode('utf-8').strip()

            if line.startswith('@'):
                data_values = line.split('\t')
                data_values[0] = data_values[0][1:]

                t_values.append(float(data_values[0]))
                WE_potential_values.append(float(data_values[1]))
                CE_potential_values.append(float(data_values[2]))

    except (UnicodeDecodeError, NameError, SerialException):  # Catch SerialException
        pass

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
