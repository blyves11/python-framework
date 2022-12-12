##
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
import sklearn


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
y_combined = r * np.abs(np.asarray(integral)) + (1-r) * np.asarray(result)
decision_bound= (np.average(y_combined[:60])+np.average(y_combined[60:]))/2
sample_25=y_combined[:60]
sample_20=y_combined[60:]
number_misclass_25=sample_25[sample_25<decision_bound]
number_misclass_20=sample_20[sample_20>decision_bound]
score=(len(number_misclass_20)+len(number_misclass_25))/120
print(score)
x=np.linspace(1,60,60)
x2=np.linspace(61,120,60)
##




##
def plot_4(self,start):
    for i in range(60,120,4):
        up_potential = am.dataFrame['measurement_up_potential'].values[i]

        index = np.where(np.logical_and(up_potential > 0, up_potential < 0.35))
        interval_start = min(index[0])
        interval_stop = max(index[0])


        fig2, axs2 = plt.subplots(1, 3,figsize=(15, 10))

        axs2[ 0].plot(am.dataFrame['prescan_potential'].values[i  ],am.dataFrame['prescan_current'].values[i  ],color='red',label=str(i  ))
        axs2[ 0].plot(am.dataFrame['prescan_potential'].values[i+1],am.dataFrame['prescan_current'].values[i+1],color='blue',label=str(i+1))
        axs2[ 0].plot(am.dataFrame['prescan_potential'].values[i+2],am.dataFrame['prescan_current'].values[i+2],color='yellow',label=str(i+2))
        axs2[ 0].plot(am.dataFrame['prescan_potential'].values[i+3],am.dataFrame['prescan_current'].values[i+3], color='black',label=str(i+3))
        axs2[0].plot(am.dataFrame['prescan_potential'].values[i + 3], np.average(am.dataFrame['prescan_current'].values[60:]),'--',label='average')
        axs2[0].legend()

        axs2[0].set_title('prescan current')




        axs2[ 1].plot(am.dataFrame['measurement_up_potential'].values[i][:interval_stop], am.dataFrame['measurement_up_current'].values[i][:interval_stop], color='red',label=str(i  ))
        axs2[ 1].plot(am.dataFrame['measurement_up_potential'].values[i + 1][:interval_stop], am.dataFrame['measurement_up_current'].values[i + 1][:interval_stop],color='blue',label=str(i+1))
        axs2[ 1].plot(am.dataFrame['measurement_up_potential'].values[i + 2][:interval_stop], am.dataFrame['measurement_up_current'].values[i + 2][:interval_stop],color='yellow',label=str(i+2))
        axs2[ 1].plot(am.dataFrame['measurement_up_potential'].values[i + 3][:interval_stop], am.dataFrame['measurement_up_current'].values[i + 3][:interval_stop],color='black',label=str(i+3))
        axs2[1].plot(am.dataFrame['measurement_up_potential'].values[i + 3][:interval_stop],
                     np.average(am.dataFrame['measurement_up_current'].values[60:])[:interval_stop],'--',label='average')
        axs2[1].legend()
        axs2[1].set_title('peak and integral')
        axs2[ 2].plot(am.dataFrame['measurement_up_potential'].values[i][interval_stop:], am.dataFrame['measurement_up_current'].values[i][interval_stop:], color='red',label=str(i  ))
        axs2[ 2].plot(am.dataFrame['measurement_up_potential'].values[i + 1][interval_stop:], am.dataFrame['measurement_up_current'].values[i + 1][interval_stop:],color='blue',label=str(i+1))
        axs2[ 2].plot(am.dataFrame['measurement_up_potential'].values[i + 2][interval_stop:], am.dataFrame['measurement_up_current'].values[i + 2][interval_stop:],color='yellow',label=str(i+2))
        axs2[ 2].plot(am.dataFrame['measurement_up_potential'].values[i + 3][interval_stop:], am.dataFrame['measurement_up_current'].values[i + 3][interval_stop:],color='black',label=str(i+3))
        axs2[2].plot(am.dataFrame['measurement_up_potential'].values[i + 3][interval_stop:],
                     np.average(am.dataFrame['measurement_up_current'].values[60:])[interval_stop:],'--',label='average')
        axs2[2].legend()
        axs2[2].set_title('cutoff')
        plt.yticks()
        plt.savefig('/Users/timwunsch/Desktop/semester project/20OD/'+'feature_plot'+str(i)+'-'+str(i+4)+'.png',format='png',dpi=1200)

def plot_peak_cutoff(self,result,title):
    plt.figure()
    plt.scatter(self.dataFrame['max_prescan'],self.dataFrame['cutoff_current'])
    plt.title('max prescan against cutoff current')
    plt.savefig(
        '/Users/timwunsch/Desktop/semester project/yy_plots/' + title  + '.png',
        format='png', dpi=1200)

plot_peak_cutoff(am,result, title='prescan_against_cutoff')
##
def plot_by_index(self,number_of_plots,number_of_subplots,flags,index,title):
    for i in range(number_of_plots):
        fig, axs = plt.subplots(1, number_of_subplots, figsize=(15, 10))
        axs=axs.ravel()
        for subplot in range(number_of_subplots):
            for sample in index[i]:
                axs[subplot].plot(self.dataFrame[flags[subplot][0]].values[0],self.dataFrame[flags[subplot][1]].values[sample],label=str(sample))


            axs[subplot].set_title(flags[subplot][1])
            axs[subplot].legend()
        plt.savefig(
            '/Users/timwunsch/Desktop/semester project/small_peak/' + title + str(i)+  '.png',
            format='png', dpi=1200)
index=np.where(np.asarray(result)<3*10**-6)
index=index[0]
index=index[:25]
index=index.reshape((5,5))

flags=[['prescan_potential','prescan_current'],['start_up_current','start_up_current'],['peak_potential','peak_current'],['rise_potential','rise_current']]
plot_by_index(self=am,number_of_plots=5,number_of_subplots=3,flags=flags,index=index,title='small_peak')
def plot_y_potential_independent(self,index,title,flag):
    plt.figure(figsize = (15, 10))
    plt.plot(np.average(self.dataFrame[flag].values[:60]),self.dataFrame['flag'].values[index[1]])
    plt.title()
    plt.savefig(
        '/Users/timwunsch/Desktop/semester project/time independent/' +'average and'+str(index[1]) + '.png',
        format='png', dpi=1200)
#for i in range(20):

    #plot_y_potential_independent(am,[i,i])



upcurrent=am.dataFrame['measurement_up_current'].values
uppotential=am.dataFrame['measurement_up_potential'].values


##

##
plt.figure()
plt.scatter(x2, sample_25, c='blue',label='2.5 OD')
plt.scatter(x,sample_20,c='red',label='2.0 OD')
plt.axhline(y = decision_bound, color = 'b', linestyle = '--',label='decision_bound')
plt.title('prediction accuracy of 55%')
plt.legend()
plt.savefig('/Users/timwunsch/Desktop/semester project/conventional_method_prediction.jpeg')
plt.show()
##
plt.figure()
plt.scatter(am.dataFrame['full_current'].values[0],am.dataFrame['full_current'].values[1])
plt.show()

plt.figure()
plt.plot(am.dataFrame['full_time'].values[0],am.dataFrame['full_current'].values[0])
plt.show()