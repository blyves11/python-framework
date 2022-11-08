##
import numpy as np
#import tensorflow as tf
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from git_clone.auxilliaries_pkg.auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines
from git_clone.data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
from sklearn.ensemble import ExtraTreesClassifier
import matplotlib.pyplot as plt
from scipy.stats import norm
from statistics import NormalDist
am = Autolab_Measurement()
from sklearn.linear_model import LassoCV

basedir=r"C:\Users\wuens\polybox\Shared\Bisherige Daten\120 s plating"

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

##
y=[0,0,0,0,0.001,0.001,0.001,0.001,0.003,0.003,0.003,0.003,0.003,0.01,0.01,0.01,
   0.03,0.03,0.03,0.03,0.03,
   0.1,0.1,0.1,0.1,0.1,
   0.3,0.3,0.3,
   1,1,1,1,1,1,1,
   3,3,3,
   10,10,10
    ]
##
y_class=[0,0,0,0,1,1,1,1,2,2,2,2,2,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,7,7,7,7,7,7,7,8,8,8,9,9,9]
def add_data_points(data):

    for name,label  in data:
        directory = basedir  +'\\'+'Strip'+ str(name)+ '\\'


        am.add_data_measurement(directory,'measurement(3).txt',str(name),concentration=label)


def get_training_data(self,flag):

    if flag=='current_OCP':
        x_data=np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,'current_val'])+1))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame.loc[sample,'current_val']
            currs=currs.flatten()

            x_data[sample,0:len(currs)]= currs

        x_data[:,-1]=self.dataFrame['OCP'].values

    elif flag=='measurement_up_current':


        x_data = np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,flag])))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame[flag].values[sample]
            x_data[sample,:]=currs
    elif flag=='current_val':
        x_data=np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,flag])))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame.loc[sample,flag]
            currs=currs.flatten()

            x_data[sample,0:len(currs)]= currs
    y_data= np.copy(self.dataFrame['concentration'].values)
    return x_data,y_data

data=list(zip(names1, y))
add_data_points(data)
##
def plot_measurement(self,i):
    plt.figure()
    plt.scatter(np.linspace(0,100,len(self.dataFrame['measurement_up_current'].values[i])),self.dataFrame['measurement_up_current'].values[i])
    plt.title('currents during measurement cycle')
    plt.show()
##
def plot_prediction_and_true_value(matrix):
    x_data = list(range(len(matrix[0,:])))
    plt.figure()
    plt.scatter(x_data, matrix[0,:], c='r', label='prediction')
    plt.scatter(x_data,matrix[1,:],c='b',label='true concentration')
    plt.xlabel('sample')
    plt.ylabel('concentration in OD')
    plt.title('gold concentrations of samples')
    plt.legend()
    plt.semilogy()
    plt.show()

##
def lasso(x_train,y_train):
    y_pred=np.zeros((42))


    for i in range(0,len(x_train)):
        x_work=np.copy(x_train)
        y_work=np.copy(y_train)
        x_test=x_work[i,:]


        x_test=x_test.reshape((1,-1))

        x_work=np.delete(x_work,i,0)
        y_work=np.delete(y_work,i,0)

        las=LassoCV(cv=10).fit(x_work,y_work)
        print(las.coef_)

        y_pred[i]=las.predict(x_test)
    coefs=las.coef_
    score=(1-(((y_train - y_pred)** 2).sum())/(((y_train - y_train.mean()) ** 2).sum()))
    return y_pred, score,coefs


##
x_train,y_train=get_training_data(am,'current_val')
##
for idx,sample in enumerate(x_train):
    plt.figure()
    plt.scatter(np.linspace(0,100,len(sample)),sample)
    plt.title('currents for concentration:'+str(y_train[idx]))
    plt.show()
##
integral1 = am.integrated_signal(-0.2,0,)
integral2= am.integrated_signal(-0.4,-0.2,)
integral3=am.integrated_signal(-0.6,-0.4,)

##
am.find_peak_general(cutoff = 0.3)
result = []
counter=0
for i in range(len(y)):
    if (am.dataFrame['measurement_up_current_current_max'].values[i] != -1):
        result.append(am.dataFrame['measurement_up_current_current_max'].values[i])

    else:
        print(i)
        # search = am.dataFrame['measurement_up_current'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        # search_pot = am.dataFrame['measurement_up_potential'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        search = am.dataFrame['measurement_up_current'].values[i][(am.dataFrame['measurement_up_potential'].values[i]>0.08)& (am.dataFrame['measurement_up_potential'].values[i]<0.5)]
        print(search.max())
        result.append(search.max())
##

max_potential=am.dataFrame['max_prescan'].values
cutoff_current=am.dataFrame['max_current'].values
x_train=np.column_stack((max_potential,np.asarray(result),cutoff_current,integral1,integral2,integral3))
y_train=am.dataFrame['concentration'].values
pred,score,coefs=lasso(x_train,y_train)
##

matrix=np.zeros((2,42))
matrix[0,:]=pred
matrix[1,:]=y_train
plot_prediction_and_true_value(matrix)
##
y_new=[1+sample for sample in y]
y=np.log(y_new)
