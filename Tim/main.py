##
import numpy as np
import tensorflow as tf
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from git_clone.auxilliaries_pkg.auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines
from git_clone.data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement

import pandas as pd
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
##
test=[79,104,67,83,90,101,99,60,108,111]
y_test=[0, 0.001,0.003,0.01,0.03,0.1,0.3,1,3,10]


##
print(len(names1))
##
full_training= np.zeros((42,1766))
counter=0

for name in names1:

    directory = basedir +  'Strip' + str(name)+ '\\'
    one = 'measurement(1).txt'
    two= 'measurement(2).txt'
    three = 'measurement(3).txt'

    data = pd.read_csv(directory + one, delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64},float_precision='round_trip')
    data2=pd.read_csv(directory+two, delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64})
    data3=pd.read_csv(directory+three, delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64})
    datafull=pd.concat((data,data2,data3))

    training= datafull.to_numpy()

    training=training.flatten()
    full_training[counter,:]=training
    counter= counter +1
##
full_training= normalize(full_training,axis=1, norm='l1')
##
pca = PCA(n_components=20)
pca.fit(full_training)
new_x=pca.transform(full_training)

##
reg = LinearRegression().fit(full_training, y)
print(reg.score(full_training, y))
print(reg.get_params())
##
print(len(test))
##
testset= np.zeros((10,1766))
counter=0
for name in test:

    directory = basedir +  'Strip' + str(name)+ '\\'
    one = 'measurement(1).txt'
    two= 'measurement(2).txt'
    three = 'measurement(3).txt'

    data = pd.read_csv(directory + one, delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64},float_precision='round_trip')
    data2=pd.read_csv(directory+two, delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64})
    data3=pd.read_csv(directory+three, delimiter='\t',usecols={'WE(1).Current (A)'},dtype={'WE(1).Current (A)': np.float64})
    datafull=pd.concat((data,data2,data3))

    training= datafull.to_numpy()

    training=training.flatten()
    testset[counter,:]=training
    counter= counter +1
testset= normalize(testset,axis=1, norm='l1')
print(reg.predict(testset))
##
pca_reg = LinearRegression().fit(new_x, y)
print(pca_reg.score(new_x, y))

#0 übergang  integral bis 0.4
#-0.2-0
#-0.4--0.2
#0.4 bis ende
#-1.2 --0.4
#ocp
#
am = Autolab_Measurement()
def add_currents(self, new_directory, fname_potential, label):
    """
    Add plating potential from autolab measurement.
    :param new_directory: Path to the measurement data.
    :param fname_potential: File name of the plating potential.
    :param label: Label of measurement.
    """
##
directory = basedir +  'Strip' + str(37)+ '\\'
data3=pd.read_csv(directory+'measurement.txt', delimiter='\t',usecols={'OCP value (V)'},dtype={'OCP value (V)': np.float64})
