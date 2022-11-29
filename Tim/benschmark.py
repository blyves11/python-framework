import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
from scipy.stats import norm
from statistics import NormalDist
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
from sklearn.model_selection import KFold
import sys

am=Autolab_Measurement()
basedir=r"/Users/timwunsch/Desktop/semester project/TW005(2.5OD)"
basedir2=r"/Users/timwunsch/Desktop/semester project/TW006(2.0OD)"




def add_data_points(data,basedir,length):

    for name,label  in data:
        directory = basedir  +'/'+ str(name)+ '/'
        am.add_data_measurement_TIM(directory,'measurement(3).txt',str(length+name),concentration=label)
name_25=range(1,61)
name_20=range(1,61)
label_25=[2.5 for i in range(0,61)]
label_20=[2.0 for i in range(0,61)]
data_25=list(zip(name_25,label_25))
data_20=list(zip(name_20,label_20))
add_data_points(data_25,basedir,0)
add_data_points(data_20,basedir2,60)
integral = am.integrated_signal(-0.2,0)
am.find_peak_general(cutoff = 0.3)
result = []
counter=0
for i in range(len(am.dataFrame)):
    if (am.dataFrame['measurement_up_current_current_max'].values[i] != -1):
        result.append(am.dataFrame['measurement_up_current_current_max'].values[i])

    else:
        # search = am.dataFrame['measurement_up_current'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        # search_pot = am.dataFrame['measurement_up_potential'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        search = am.dataFrame['measurement_up_current'].values[i][(am.dataFrame['measurement_up_potential'].values[i]>0.08)& (am.dataFrame['measurement_up_potential'].values[i]<0.5)]
        print(search.max())
        result.append(search.max())
r=0.1
y_combined = r * np.abs(np.asarray(integral)) / np.max(np.abs(np.asarray(integral))) + (1-r) * np.asarray(result) / np.max(np.asarray(result))
decision_bound= (np.average(y_combined[:60])+np.average(y_combined[60:]))/2
sample_25=y_combined[:60]
sample_20=y_combined[60:]
number_misclass_25=sample_25[sample_25<decision_bound]
number_misclass_20=sample_20[sample_20>decision_bound]
score=(len(number_misclass_20)+len(number_misclass_25))/120
print(score)
x=np.linspace(1,60,60)
##

plt.figure()
plt.scatter(x, sample_25, c='blue')
plt.scatter(x, sample_20, c='red')
plt.plot()
