##
import numpy as np
#import tensorflow as tf
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from git_clone.auxilliaries_pkg.auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines
from git_clone.data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
import pandas as pd

am = Autolab_Measurement()

def add_currents(self, new_directory, label):
    """
    Add plating potential from autolab measurement.
    :param new_directory: Path to the measurement data.
    :param fname_potential: File name of the plating potential.
    :param label: Label of measurement.
    """
    current_values = pd.read_csv(new_directory,delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64})
    print(current_values.values)
    plating_data = {
        'current_val': current_values.values,
        'label':label,
        #'OCP':Ocp
    }


    self.dataFrame = self.dataFrame.append(plating_data, ignore_index=True)

basedir=r"C:\Users\wuens\polybox\Shared\Bisherige Daten\120 s plating\\"

names1 = [
    76,77,78,79, #0 OD 79test
    #70,
    71,72,103,104, # 0.001 OD 104 test
    40,41,65,66,67, #0.003 OD 67 test
    37,82,83, #0.01 OD 83 test
    85,87,88,89,90,  #0.03 OD 90 test
    92,93,94,100,101, #0.1 OD 101 test
    #95,96,
     97,98,99, #0.3 PD 0.
    52,53,56,57,58,59,60, #1 OD 60 test
    106,107,108, #3 OD 108 test
    109,110,111 #10 OD 111 test

]
y=[0,0,0,0,0.001,0.001,0.001,0.001,0.003,0.003,0.003,0.003,0.003,0.01,0.01,0.01,
   0.03,0.03,0.03,0.03,0.03,
   0.1,0.1,0.1,0.1,0.1,
   0.3,0.3,0.3,
   1,1,1,1,1,1,1,
   3,3,3,
   10,10,10
    ]
data=list(zip(names1, y))

for name,label  in data:

    directory = basedir +  'Strip' + str(name)+ '\\'

    three = 'measurement(3).txt'
    add_currents(am,directory+ three,label )

##

def get_training_data(self):
    x_data=np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,'current_val'])))

    for sample in range(0,len(self.dataFrame)):

        currs=self.dataFrame.loc[sample,'current_val']
        currs=currs.flatten()
        x_data[sample,:]=currs
    y_data=self.dataFrame.loc[:,'label']
    return x_data,y_data
##
x,y=get_training_data(am)

