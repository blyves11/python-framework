##
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from git_clone.data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
am=Autolab_Measurement()
basedir=r"Z:\alex_yves\Experiments_confidential\Tim Wuensch\TW005(2.5OD)"
basedir2=r"Z:\alex_yves\Experiments_confidential\Tim Wuensch\TW006(2.0OD)"




def add_data_points(data,basedir,length):

    for name,label  in data:
        directory = basedir  +'\\'+ str(name)+ '\\'
        am.add_data_measurement_TIM(directory,'measurement(3).txt',str(length+name),concentration=label)
name_25=range(1,31)
name_20=range(1,29)
label_25=[2.5 for i in range(0,30)]
label_20=[2.0 for i in range(0,28)]
data_25=list(zip(name_25,label_25))
data_20=list(zip(name_20,label_20))
add_data_points(data_25,basedir,0)
add_data_points(data_20,basedir2,30)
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

std_25=np.std(result[0:30])
std_20=np.std(result[30:58])
cv_25=std_25/np.average(result[0:30])
cv_20=std_20/np.average(result[30:58])
print(result)

##
fig1, axs1 = plt.subplots(1, 2)

axs1[0].scatter(am.dataFrame['label'].values[:30],result[0:30])
axs1[0].set_title('2,5 OD peak heights with CV:'+str(cv_25))
axs1[1].scatter(am.dataFrame['label'].values[30:58],result[30:58])
axs1[1].set_title('2,0 OD peak heights with CV:'+str(cv_20))
plt.show()
print(result)
fig2, axs2 = plt.subplots(1, 2)

axs2[0].scatter(am.dataFrame['measurement_up_time'].values[0],am.dataFrame['measurement_up_current'].values[0],color='red')
axs2[0].scatter(am.dataFrame['measurement_up_time'].values[0],am.dataFrame['measurement_up_current'].values[1],color='blue')
axs2[0].scatter(am.dataFrame['measurement_up_time'].values[0],am.dataFrame['measurement_up_current'].values[2],color='yellow')
axs2[0].scatter(am.dataFrame['measurement_up_time'].values[0],am.dataFrame['measurement_up_current'].values[3],color='black')
axs2[0].set_title('2,5 OD up scan currents:'+str(cv_25))
axs2[1].scatter(am.dataFrame['measurement_up_time'].values[30],am.dataFrame['measurement_up_current'].values[30],color='red')
axs2[1].scatter(am.dataFrame['measurement_up_time'].values[30],am.dataFrame['measurement_up_current'].values[31],color='blue')
axs2[1].scatter(am.dataFrame['measurement_up_time'].values[30],am.dataFrame['measurement_up_current'].values[32],color='yellow')
axs2[1].scatter(am.dataFrame['measurement_up_time'].values[30],am.dataFrame['measurement_up_current'].values[33],color='black')
axs2[1].set_title('2,0 OD up scan currenst:')
plt.show()
print(result)
