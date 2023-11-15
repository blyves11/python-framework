import pandas as pd
import plotly.express as px
import matplotlib.pylab as plt

# Read data from CSV
directory= r'Z:\alex_yves\Experiments_confidential\_group_project23\Jakub_Kosior_Hemetron_Potentiostat_v3.1_measurements\09.11.2023\Trial 5\\'
fname = 'C1r-afamplif- ground-550k300000.csv'
df = pd.read_csv(directory+fname, skiprows = 4)



# plt.plot(df['Time'][0:10000],df['Ampl'][0:10000])
# plt.show()

# Create figure
fig = px.line(df, x=df['Time'][0:100], y=df['Ampl'][0:100], title='Amplitude vs. Time')
fig.show()
