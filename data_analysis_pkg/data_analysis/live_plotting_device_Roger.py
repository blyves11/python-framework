
#pyserial, IPython,  jupyter_dash, dash, dash_mantine_components
import pandas as pd
import serial
import serial.tools.list_ports
import datetime
from io import StringIO
import plotly as plotly
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go
from IPython.display import clear_output
import json
import plotly.io as pio
import glob
import os
from os import path
import time
from scipy.signal import find_peaks

datasetPath = 'data'
useDarkTheme = True

dashTheme = 'dark' if useDarkTheme else 'light'
pio.templates.default = 'plotly_dark' if useDarkTheme else 'plotly_white'


def computeDatasetPost(data, eventData):
    """ Post process a complete dataset """
    lastStage = eventData[eventData['stageId'] == eventData['stageId'].max()].iloc[0]
    t_zero = (lastStage['t_end'] + lastStage['t_start']) / 2
    subset = data[data.index > t_zero]

    peakId, peakInfo = find_peaks(subset['I [uA]'], prominence=1, width=1)
    return subset.iloc[peakId]

colNamesComputed = ['Dac_err [V]', 'I_expected [uA]', 'I_error [uA]', 'dI/dt [uA/s]', 'd2I/dt2 [uA/s]']
def computeDatasetCols(data, prevRow = None):
    """ Compute columns that are functions of other columns"""
    data['Dac_err [V]'] = (data['RE [V]'] - data['Dac [V]'])#.rolling(10, center=True).mean()

    data['R'] = (data['Dataset'].str.extract('.*_(.+)kOhm').astype(float) * 1e3).fillna(1)
    data['I_expected [uA]'] = data['RE [V]'] / data['R'] * 1e6
    data['I_error [uA]']    = data['I [uA]'] - data['I_expected [uA]']

    data = pd.concat([prevRow, data])
    data['dI/dt [uA/s]']   = (data['I [uA]'].diff() / data.index.to_series().diff()).rolling(50, center=True).mean()
    data['d2I/dt2 [uA/s]'] = (data['dI/dt [uA/s]'].diff() / data.index.to_series().diff()).rolling(20, center=True).mean()

    if prevRow is not None:
        data = data.iloc[1:]
    return data

colNames = ['I [uA]', 'CE [V]', 'RE [V]', '-5V [V]', 'Dac [V]'] + colNamesComputed
def loadDatasets(names = []):
    """ Load a list of datasets from their csv files into the dataframe"""
    global datasetNames, data, eventData, peakData
    datasetNames = names
    data = None
    eventData = None
    peakData = None

    for i in names:
        if path.isfile(f'{i}_data.csv'):
            df = pd.read_csv(f'{i}_data.csv', comment='{', index_col=0,
                             dtype={'Time [s]':float, 'I [uA]':float, 'CE [V]':float, 'RE [V]':float, '-5V [V]':float, 'Dac [V]':float})
            df['Dataset'] = i
            data = df if data is None else pd.concat([data, df])

            if path.isfile(f'{i}_stages.csv'):
                events = pd.read_csv(f'{i}_stages.csv')
                events['Dataset'] = i
                eventData = pd.concat([eventData, events])

    if data is not None:
        data = computeDatasetCols(data)
        if eventData is not None:
            for i in eventData['Dataset'].unique():
                peak = computeDatasetPost(data[data['Dataset'] == i], eventData[eventData['Dataset'] == i])
                peak['Dataset'] = i
                peak['type'] = 'peak'
                peakData = pd.concat([peakData, peak])



loadDatasets()

data



import plotly.express as px
from jupyter_dash import JupyterDash
from dash import Dash, dcc, html, Input, Output, State, ctx
import dash_mantine_components as dmc



plotlyModeBarButtonsToRemove = ['select2d', 'lasso2d']
plotlyModeBarButtonsToAdd = ['drawrect', 'drawcircle', 'drawline', 'drawopenpath', 'eraseshape']
dccGraphConfig={'modeBarButtonsToRemove':plotlyModeBarButtonsToRemove, 'modeBarButtonsToAdd':plotlyModeBarButtonsToAdd,
                'toImageButtonOptions':{
                    'format': 'svg', # one of png, svg, jpeg, webp
                    'filename': 'plot-capture',
                    'height': 600,
                    'width': 1200,
                    'scale': 1 # Multiply title/legend/axis/canvas sizes by this factor
                }}

def dashAnnotateFig(fig, varName, yaxis_title, events, peaks):
    """ Add annotations and layout a single plot """
    fig.update_layout(yaxis_title=yaxis_title, uirevision="fixed")
    if events is not None:
        for idx, row in events.iterrows():
            fig.add_vrect(x0=row['t_start'], x1=row['t_end'], fillcolor=plotly.colors.DEFAULT_PLOTLY_COLORS[row['stageId']], opacity=0.1,
                          annotation_text=f'{row["stageId"]}')
    fig.add_hline(0, opacity=0.2)
    if peaks is not None:
        if varName is not None:
            fig.add_traces(px.scatter(peaks, y=varName, color='Dataset').update_traces(marker_size=15, marker_line_width=1, marker_symbol='star', showlegend=True).data)
        else:
            for idx, row in peaks.iterrows():
                fig.add_vline(idx, opacity=0.2, line_color="green")

    # For display on slides
#     fig.update_layout(font=dict(size=32))
#     fig.update_traces(line_width=4)

def dashPlot(data, events, peaks, showEventData, showPeakData, showMarkers, byVarEnabled, byDatasetEnabled, editable, zeroStageId = 0):
    """ Generate all plots to be displayed with a dcc.Graph on the dashboard """

    # Set zero point for time variables
    timeOffsets = events[events['stageId'] == zeroStageId][['Dataset', 't_start']]
    timeOffsets = timeOffsets.rename(columns={'t_start':'t_offset'})

    data['Time [s]'] = data.index
    data = data.merge(timeOffsets, how='left')
    data['t_offset'] = data['t_offset'].fillna(0)
    data['Time [s]'] = data['Time [s]'] - data['t_offset']
    data = data.set_index('Time [s]')

    events = events.merge(timeOffsets, how='left')
    events['t_offset'] = events['t_offset'].fillna(0)
    events['t_start']  = events['t_start'] - events['t_offset']
    events['t_end']    = events['t_end'] - events['t_offset']

    if peaks is not None:
        peaks['Time [s]'] = peaks.index
        peaks = peaks.merge(timeOffsets, how='left')
        peaks['t_offset'] = peaks['t_offset'].fillna(0)
        peaks['Time [s]'] = peaks['Time [s]'] - peaks['t_offset']
        peaks = peaks.set_index('Time [s]')

    events = events if showEventData else None
    peaks  = peaks if showPeakData else None
    config = dccGraphConfig
    config['editable'] = editable

    varGraphs = []
    for v in byVarEnabled:
        if v not in data.columns.tolist():
            print("Plots: Variable not a columns in dataframe.")
            continue

        f = px.line(data, y=v, color='Dataset', markers=showMarkers)
        dashAnnotateFig(f, v, v, None if events is None else events[events['Dataset'] == data['Dataset'].iloc[0]], peaks)
        varGraphs.append(dcc.Graph(figure=f, id=f'var-graph-{v}', config=config))

    datasetGraphs = []
    if byDatasetEnabled:
        for i in data['Dataset'].unique():
            f = px.line(data[data['Dataset'] == i], y=byDatasetEnabled, title=i, markers=showMarkers)
            dashAnnotateFig(f, None, "Value", None if events is None else events[events['Dataset'] == i], peaks)
            datasetGraphs.append(dcc.Graph(figure=f, id=f'dataset-graph-{i}', config=config))

    return varGraphs, datasetGraphs


data = None
eventData = None
datasetNames = None

def HoverInfo(comp, info):
    return dmc.HoverCard(shadow="md", openDelay=1000, withArrow=True, children=[
        dmc.HoverCardTarget(comp),
        dmc.HoverCardDropdown(dmc.Text(info, size="sm"))],
                         style={'display': 'inline-block', 'margin':'4px'})

#app = JupyterDash(__name__, external_stylesheets=[dmc.theme.DEFAULT_COLORS, "https://codepen.io/chriddyp/pen/bWLwgP.css", "https://fonts.googleapis.com/css2?family=Inter:wght@100;200;300;400;500;900&display=swap"])
app = Dash(__name__)

# The HTML like layout of the website
app.title = "LFA Reader"
app.layout = dmc.MantineProvider(dmc.Stack([
    dmc.Title("LFA Reader", order=1, align='center'),
    dmc.Paper([
        HoverInfo(dmc.Button('Refresh List', id='refresh-dataset-list', n_clicks=0, variant='outline'), "Refresh dataset list to find newly recorded data."),
        HoverInfo(dmc.Switch(id='enable-stage-regions', label='Annotations', checked=True), "Show plot annotations like protocol stages."),
        HoverInfo(dmc.Switch(id='enable-peak-annotation', label='Peaks', checked=True), "Show detected peaks."),
        HoverInfo(dmc.Switch(id='enable-markers', label='Markers', checked=True), "Show datapoint markers."),
        HoverInfo(dmc.Switch(id='enable-interval-update', label='Live Update', checked=True), "Enable when recording new data, disable when analyzing large datasets."),
        HoverInfo(dmc.Switch(id='enable-editable-plots', label='Editable Plots', checked=False), "Enable to edit text labels for exporting."),
        dmc.NumberInput(id='zero-stage-id', label="Zero point stage id", description="Set the time zero point", value=0, min=0, step=1, style={"width": 150}),
        dcc.Dropdown(id='dataset-dropdown', multi=True),
        dcc.Dropdown(colNames, ['I [uA]', 'Dac [V]', 'CE [V]', 'RE [V]'], id='by-var-enabled-dropdown', multi=True),
        dmc.Space(),
        dmc.Title("Select a Dataset", id='dataset-name', order=3),
        dmc.Title("By Variable", order=2),
        dmc.Text('', id='load-info'),
        dmc.Text('', id='debug-text'),
    ], shadow="xs", radius='md', p='lg', style={'marginLeft': '20%', 'marginRight': '20%', 'marginBottom':'6px'}),
    html.Div(id='var-graphs'),
    dmc.Paper([
        dmc.Title("By Dataset", order=2),
        dcc.Dropdown(colNames, ['Dac [V]', 'CE [V]', 'RE [V]'], id='by-dataset-enabled-dropdown', multi=True)
    ], shadow="xs", radius='md', p='lg', style={'marginLeft': '20%', 'marginRight': '20%', 'marginBottom':'6px'}),
    html.Div(id='dataset-graphs'),
    dcc.Interval(
        id='interval-component',
        interval=3000, # ms
        n_intervals=0
    )],
    spacing="x2"),
    theme={
        "colorScheme": dashTheme,
        "fontFamily": "'Inter', sans-serif",
        "primaryColor": "indigo",
        "components": {
            "Button": {"styles": {"root": {"fontWeight": 400}}},
            "Alert": {"styles": {"title": {"fontWeight": 500}}},
            "AvatarGroup": {"styles": {"truncated": {"fontWeight": 500}}},
        },
        'justify':'center'
    },
    inherit=True,
    withGlobalStyles=True,
    withNormalizeCSS=True
)

# Here are all the callbacks, they are triggered when one of the inputs changes

@app.callback(Output('interval-component', 'disabled'), Input('enable-interval-update', 'checked'))
def live_update(isLive):
    return not isLive

@app.callback(Output('dataset-dropdown', 'options'), Input('refresh-dataset-list', 'n_clicks'))
def refresh_dataset_list(n_clicks):
    datasetList = pd.Series(glob.glob(path.join(datasetPath, "*.log")))
    datasetList = pd.concat([datasetList[~datasetList.str.contains("_events")].str.removesuffix(".log")])
    return datasetList.iloc[::-1]

@app.callback(
    Output('load-info', 'children'),
    Output('dataset-name', 'children'),
    Input('dataset-dropdown', 'value')
)
def select_dataset(selected):
    if selected is None or len(selected) == 0:
        loadDatasets()
        return f"No data loaded", "Select a Dataset"

    startTime = time.process_time()
    loadDatasets(selected)
    loadTime = time.process_time() - startTime
    loadText = f'{data.shape} data loaded in {loadTime / 1e3} s'

    return loadText, ', '.join(selected)

@app.callback(
    Output('debug-text', 'children'),
    Output('var-graphs', 'children'),
    Output('dataset-graphs', 'children'),
    Output('interval-component', 'interval'),
    Input('interval-component', 'n_intervals'),
    Input('dataset-name', 'children'),
    Input('by-var-enabled-dropdown', 'value'),
    Input('by-dataset-enabled-dropdown', 'value'),
    Input('enable-stage-regions', 'checked'),
    Input('enable-peak-annotation', 'checked'),
    Input('enable-markers', 'checked'),
    Input('enable-editable-plots', 'checked'),
    Input('zero-stage-id', 'value'),
    State('interval-component', 'disabled'),
    prevent_initial_call=True
)
def update_graph(n_intervals, name, byVarEnabled, byDatasetEnabled, showEventData, showPeakData, showMarkers, editablePlots, zeroStageId, invervalDisabled):
    if data is None:
        return "", [], [], 2000

    startTime = time.process_time()
    varGraphs, datasetGraphs = dashPlot(data, eventData, peakData, showEventData, showPeakData, showMarkers, byVarEnabled, byDatasetEnabled, editablePlots, zeroStageId)

    plotTime = time.process_time() - startTime
    updateInterval = plotTime + 2000

    debugText = f'Refresh Interval: {"-" if invervalDisabled else updateInterval / 1e3} s'

    return debugText, varGraphs, datasetGraphs, updateInterval

import threading

# Your Dash layout and callbacks go here

thread_started = False
def run_dash(data, eventData, peakData):
    global thread_started
    if thread_started:
        return
    thread_started = True

    serial_ports = list(serial.tools.list_ports.comports())
    port = None
    for p in serial_ports:
        if "CH340" in p.description:
            port = p
            print(f'Using serial port {p.name}')
    if port is None:
        print("No port found.")


    # resistance = 9.87e3  # Dummy Cell (Eco Chemie)
    # resistance = 9.96e3  # Dummy Cell
    resistance = 9.98e3  # Resistor
    testId = f'{datetime.datetime.now().strftime("%m-%d_%H-%M-%S")}_live_plot_test'
    # testId = datetime.datetime.now().strftime("%m-%d_%H-%M-%S")

    if 'data' not in globals():
        data = None
        eventData = None
    protocolInProgress = False
    counterLog  = 0
    counterData = 0
    lineBuffer = ''
    header = None
    waitForInit = True

    testId = path.join(datasetPath,testId)
    print(f'testId: {testId}')

    lastBufferRow = None
    def applyDataBuffer(dataFile, lineBuffer, data, lastBufferRow):
        dataFile.flush()
        #change for different formats of the data
        #line buffer is 10 lines of strings

        buffer = pd.read_csv(StringIO(header + '\n' + lineBuffer), index_col=0, comment='#',
                             dtype={'Time [s]':float, 'I [uA]':float, 'CE [V]':float, 'RE [V]':float, '-5V [V]':float, 'Dac [V]':float})
        buffer['Dataset'] = testId
        buffer = computeDatasetCols(buffer, lastBufferRow)
        lastBufferRow = buffer.tail(2)
        data = pd.concat([data, buffer], axis=0)
        lineBuffer = ''
    #
    with serial.Serial(port.name, 115200, timeout=2) as ser, open(f'{testId}.log', 'w') as logFile, open(f'{testId}_data.csv', 'w') as dataFile, open(f'{testId}_events.log', 'w') as eventFile:
        while True:
            lineBytes = ser.readline()
            if len(lineBytes) == 0:
                continue
            line = lineBytes.decode("UTF-8").replace('\n', '')

            if waitForInit:
                if line.startswith('========== Serial Port Connected'):
                    waitForInit = False
                    print("Logging started.")
                else:
                    continue

            logFile.write(line)
            counterLog += 1
            if counterLog % 25 == 0:
                logFile.flush()

            if protocolInProgress:
                dataFile.write(line)

                if header is None:
                    header = line
                elif line[0] != '{':
                    lineBuffer += line + '\n'
                    counterData += 1

                    if counterData % 10 == 0:
                        applyDataBuffer(dataFile, lineBuffer, data, lastBufferRow)

            if line[0] == '#' or line[0] == '{':
                eventFile.write(line)
                eventFile.flush()

                if line.startswith("# Finished Protocol"):
                    protocolInProgress = False
                elif line.startswith("# Beginning protocol."):
                    protocolInProgress = True
                    counterData = 0
                elif line.startswith('{'):
                    event = json.loads(line)
                    print(event)
                    if event['type'] == 'Next Stage':
                        eventBuffer = pd.DataFrame.from_dict(event, orient='index').transpose()
                        eventBuffer['Dataset'] = testId
                        eventData = pd.concat([eventData, eventBuffer], axis=0, ignore_index=True)
                        eventData[eventData['Dataset'] == testId].to_csv(f'{testId}_stages.csv', index=False)
                    elif event['type'] == 'FSM' and event['state'] == 0:
                        applyDataBuffer(dataFile, lineBuffer, data, lastBufferRow)
                        peak = computeDatasetPost(data[data['Dataset'] == testId], eventData[eventData['Dataset'] == testId])
                        peak['Dataset'] = testId
                        peak['type'] = 'peak'
                        peakData = pd.concat([peakData, peak])
                        break;
    #

    #send comands to device
    #with serial.Serial(port.name, 921600) as ser:
    #    ser.write(('hi\r\n').encode())

    #delete
    #sdata = pd.read_csv("sample-data/v1-data.csv")
    #sdata['Time [s]'] = sdata['Time [ms]'] / 1e3
    #sdata['Applied Potential [V]'] = sdata['Dac [mV]'] / 1e3
    #sdata['CE [V]'] = sdata['CE [mV]'] / 1e3
    #sdata['I [uA]'] = sdata['I [nA]'] / 1e3
    #sdata['stageId'] = sdata['Sequence'].astype(int)
    #sdata = sdata[['Time [s]', 'Applied Potential [V]', 'CE [V]', 'I [uA]', 'stageId']]

    # sevents = sdata.groupby('stageId').first()
    # sevents['t_start'] = sevents['Time [s]']
    # sevents['t_end'] = sdata.groupby('stageId').last()['Time [s]']
    #
    # sdata = sdata.set_index('Time [s]')
    # sdata
    #
    # plotlyModeBarButtonsToRemove = ['select2d', 'lasso2d']
    # plotlyModeBarButtonsToAdd = ['drawrect', 'drawcircle', 'drawline', 'drawopenpath', 'eraseshape']
    # config={'modeBarButtonsToRemove':plotlyModeBarButtonsToRemove, 'modeBarButtonsToAdd':plotlyModeBarButtonsToAdd,
    #         'toImageButtonOptions':{
    #             'format': 'svg', # one of png, svg, jpeg, webp
    #             'filename': 'plot-capture',
    #             'height': 600,
    #             'width': 1200,
    #             'scale': 1 # Multiply title/legend/axis/canvas sizes by this factor
    #         }}
    #
    # def showSampleFig(events, fig):
    #     if events is not None:
    #         for idx, row in events.iterrows():
    #             fig.add_vrect(x0=row['t_start'], x1=row['t_end'], fillcolor=plotly.colors.DEFAULT_PLOTLY_COLORS[idx], opacity=0.1,
    #                           #                           annotation_text=idx
    #                           )
    #     fig.add_hline(0, opacity=0.2)
    #     #     fig.update_layout(font=dict(size=32))
    #     #     fig.update_traces(line_width=4)
    #     fig.show(config=config)
    #
    # showSampleFig(sevents, px.line(sdata, y='Applied Potential [V]', title='Version 1 Reference ASV Protocol'))
    # showSampleFig(sevents, px.line(sdata, y='I [uA]', title='Version 1 Reference ASV Protocol'))


# Start the server in a new thread
if __name__ == '__main__':
    t = threading.Thread(target=run_dash, args=(data, eventData, peakData))
    t.start()

    app.run_server()

    while True:
        time.sleep(1)  # Keep the main thread alive