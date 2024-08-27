import csv
import time
import dash
import asyncio
from threading import Thread
from dash import dcc, html, Output, Input, dash
from bleak import discover, BleakClient
import struct

#global shared_data

shared_data = {'WE_potential': [], 'CE_potential': [],'t_values': []}
we_pot = []
ce_pot=[]
t_values=[]

external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

app.layout = html.Div([
    #dcc.Store(id='shared-store', data=shared_data),
    dcc.Graph(id='graph-WE_potential'),
    dcc.Graph(id='graph-CE_potential'),
    dcc.Interval(
        id='interval-update',
        interval=100,
        n_intervals=0
    ),
])


def callback1(sender, data):
    global shared_data
    global we_pot,ce_pot,t_values
    value = struct.unpack('I', data)[0]
    shared_data['WE_potential'].append(1)  # Example update for WE_potential
    shared_data['CE_potential'].append(1)
    shared_data['t_values'].append(value)
    we_pot.append(1)
    ce_pot.append(1)
    t_values.append(value)
    #print('thread1', shared_data['t_values'][-10:-1])

async def read_one_data():
    print("Searching")
    devices = await discover()
    await asyncio.sleep(1)
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            async with BleakClient(d.address, timeout = 120) as client:
                print("connected")
                await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback1)
                await asyncio.sleep(120)
                break


@app.callback(
    [Output('graph-WE_potential', 'figure'),
     Output('graph-CE_potential', 'figure')],
    [Input('interval-update', 'n_intervals')]
)
def update_graph(n):
    global shared_data
    global we_pot,ce_pot,t_values

    #print('thread2', shared_data)#['t_values'])
    print(t_values)

    fig_WE_potential = {
        'data': [
            {'x': shared_data['t_values'], 'y': shared_data['WE_potential'], 'type': 'line', 'name': 'WE Potential'},
        ],
        'layout': {
            'title': 'WE Potential vs Time',
            'xaxis': {'title': 'Time'},
            'yaxis': {'title': 'WE Potential'}
        }
    }

    fig_CE_potential = {
        'data': [
            {'x': shared_data['t_values'], 'y': shared_data['CE_potential'], 'type': 'line', 'name': 'CE Potential'},
        ],
        'layout': {
            'title': 'CE Potential vs Time',
            'xaxis': {'title': 'Time'},
            'yaxis': {'title': 'CE Potential'}
        }
    }

    return fig_WE_potential, fig_CE_potential

def async_main_wrapper():
    asyncio.run(read_one_data())

if __name__ == "__main__":

    th = Thread(target=async_main_wrapper)
    th.start()
    app.run_server(debug=True)
    th.join()