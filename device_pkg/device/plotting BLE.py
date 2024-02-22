import dash
import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output
import plotly.express as px
from bleak import discover, BleakClient
import asyncio
import struct



sample_array = [1, 3, 2, 4, 3, 5, 4, 6, 5, 7]
app = dash.Dash(__name__)

# Layout of the app
app.layout = html.Div([
    dcc.Input(
        id='input-array',
        type='text',
        value=str(sample_array),
        style={'width': '100%'},
        placeholder='Enter an array (e.g., [1, 2, 3, 4])'
    ),
    dcc.Graph(id='line-plot')
])


def callback1(sender, data):
    value = struct.unpack('I', data)[0]
    sample_array.append(value)

async def read_one_data():
    print("Searching")
    devices = await discover()
    await asyncio.sleep(1)
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            found = True
            async with BleakClient(d.address, timeout = 120) as client:
                print("connected")
                await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback1)
                await asyncio.sleep(10)
                break
# Callback to update the graph based on the input array
@app.callback(
    Output('line-plot', 'figure'),
    [Input('input-array', 'value')]
)
def update_graph(input_array):
    try:
        # Parse the input string to a list
        input_list = eval(input_array)
        # Create a line plot using Plotly Express
        fig = px.line(x=list(range(1, len(input_list) + 1)), y=input_list, labels={'x': 'Index', 'y': 'Value'}, title='Array Plot')
        return fig
    except Exception as e:
        print(f"Error: {e}")
        return px.line(title='Invalid Input')

if __name__ == '__main__':

    asyncio.run(read_one_data())
    print(sample_array)
    app.run_server(debug=True)