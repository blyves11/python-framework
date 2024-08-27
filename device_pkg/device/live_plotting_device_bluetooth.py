import asyncio
import time
from dash import Dash, dcc, html, Output, Input
from BLE_functions import read_data, connect, value1  # Import your BLE data retrieval function

import pandas as pd
import plotly.express as px


external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']
app = Dash(__name__, external_stylesheets=external_stylesheets)
app.layout = html.Div([
    dcc.Graph(id='graph-WE_potential'),
    dcc.Graph(id='graph-CE_potential'),
    dcc.Interval(
        id='interval-update',
        interval=1000,  # Set your desired interval
        n_intervals=0
    ),
])

t_values = []
global t

async def update_data():
    global t
    #print(t_values)

    # Read data from the device using the obtained address
    data_value = asyncio.create_task(read_data(t))
    await asyncio.gather(data_value)
    # Append new data point to the array
    t_values.append(data_value)

@app.callback(
    [Output('graph-WE_potential', 'figure'), Output('graph-CE_potential', 'figure')],
    [Input('interval-update', 'n_intervals')]
)
def update_graph(n):

    print('tries to run read data')
    asyncio.run(read_data(t))

    t_values.append(value1)
    print(t_values)
    # Retrieve the result from the future

    df = pd.DataFrame({'time': range(len(t_values)), 'value': t_values})
    """fig_WE_potential = {
        'data': [
            {'x': t_values, 'y': t_values, 'type': 'line', 'name': 'WE Potential'},
        ],
        'layout': {
            'title': 'WE Potential vs Time',
            'xaxis': {'title': 'Time'},
            'yaxis': {'title': 'WE Potential'}
        }
    }

    fig_CE_potential = {
        'data': [
            {'x': t_values, 'y': t_values, 'type': 'line', 'name': 'CE Potential'},
        ],
        'layout': {
            'title': 'CE Potential vs Time',
            'xaxis': {'title': 'Time'},
            'yaxis': {'title': 'CE Potential'}
        }
    }"""
    print('4')
    fig_WE_potential = px.line(df, x='time', y='value', title='WE Potential vs Time')
    fig_CE_potential = px.line(df, x='time', y='value', title='CE Potential vs Time')

    print('5')
    return fig_WE_potential, fig_CE_potential

def main():

    print('in main 1')
    global t
    loop = asyncio.get_event_loop()
    future = asyncio.Future()
    # Schedule the coroutine as a task
    task = loop.create_task(connect())
    # Add a callback to the future to capture the result when the task is done
    task.add_done_callback(lambda l: future.set_result(l.result()))
    # Run the event loop until the task is complete
    loop.run_until_complete(task)
    # Retrieve the result from the future
    t = future.result()
    loop.close()
    print(t)
    print('pass 1')
    print('pass 2')

if __name__ == "__main__":
    global t
    print('start')
    loop = asyncio.get_event_loop()
    future = asyncio.Future()
    # Schedule the coroutine as a task
    task = loop.create_task(connect())
    # Add a callback to the future to capture the result when the task is done
    task.add_done_callback(lambda l: future.set_result(l.result()))
    # Run the event loop until the task is complete
    loop.run_until_complete(task)
    # Retrieve the result from the future
    t = future.result()

    task = loop.create_task(read_data())
    task = loop.create_task(start_app())
    loop.run_forever()

    app.run_server(debug=True)

