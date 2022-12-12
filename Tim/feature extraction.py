##
import numpy as np
import pandas as pd
#import tensorflow as tf
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from auxilliaries_pkg.auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines
from data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
from sklearn.ensemble import ExtraTreesClassifier
import matplotlib.pyplot as plt
from scipy.stats import norm
from statistics import NormalDist
am = Autolab_Measurement()

basedir=r"/Users/timwunsch/Desktop/semester project/120 s plating"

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
y_class=[0,0,0,0,1,1,1,1,2,2,2,2,2,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,7,7,7,7,7,7,7,8,8,8,9,9,9]
def add_data_points(data):

    for name,label  in data:
        directory = basedir  +'/'+'Strip'+ str(name)+ '/'


        am.add_data_measurement(directory,'measurement(3).txt',str(name),concentration=label)


def get_training_data(self,flag):

    if flag=='current_val':
        x_data=np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,flag])+1))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame.loc[sample,flag]
            currs=currs.flatten()

            x_data[sample,0:len(currs)]= currs

        x_data[:,-1]=self.dataFrame['OCP'].values

    elif flag=='measurement_up_current':


        x_data = np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,flag])))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame[flag].values[sample]
            x_data[sample,:]=currs
    y_data= np.copy(self.dataFrame['label'].values)
    return x_data,y_data
#logistic regression with odd one out
def logistic_reg(x_train,y_train):
    y_pred=np.zeros((42))
    score_pred=np.zeros((42,2))

    for i in range(0,len(x_train)):
        x_work=np.copy(x_train)
        y_work=np.copy(y_train)
        x_test=x_work[i,:]


        x_test=x_test.reshape((1,-1))

        x_work=np.delete(x_work,i,0)


        y_work=np.delete(y_work,i,0)


        m = LogisticRegression(
            penalty='l2',
            C=0.3,
            solver='lbfgs',

            warm_start=True,


        )

        m.fit(x_work,y_work)

        score_pred[i]=m.predict_proba(x_test)
        print('all good')
        y_pred[i]=m.predict(x_test)
    #score=(1-(((y_train - y_pred)** 2).sum())/(((y_train - y_train.mean()) ** 2).sum()))
    return y_pred, score_pred, #score
##
def plot_measurement(self,i):
    plt.figure()
    plt.scatter(np.linspace(0,100,len(self.dataFrame['measurement_up_current'].values[i])),self.dataFrame['measurement_up_current'].values[i])
    plt.title('currents during measurement cycle')
    plt.show()
data=list(zip(names1, y))
add_data_points(data)
#am.smoothen_data('measurement_up_current')
#am.adjust_for_local_min(cutoff = 0.35,non_peak_value=0.05)
#am.normalize('measurement_up_current')
##

plot_measurement(am,40)
##
x_train,y_train=get_training_data(am,'current_val')
TOP_FEATURES = 15
forest = ExtraTreesClassifier(n_estimators=42, max_depth=10, random_state=1)
forest.fit(x_train, y_class)
importances = forest.feature_importances_
std = np.std(
    [tree.feature_importances_ for tree in forest.estimators_],
    axis=0
)
indices = np.argsort(importances)[::-1]
indices = indices[:TOP_FEATURES]

print('Top features:')
for f in range(TOP_FEATURES):
    print('%d. feature %d (%f)' % (f + 1, indices[f], importances[indices[f]]))
##

x_smol=np.zeros((42,TOP_FEATURES))

for i in range(TOP_FEATURES):
    x_smol[:,i]=x_train[:,indices[i]]
##
x_smol=normalize(x_smol)
##
integral = am.integrated_signal(-0.2,0,)

am.find_peak_general(cutoff = 0.3)
result = []
counter=0
for i in range(len(y)):
    if (am.dataFrame['measurement_up_current_current_max'].values[i] != -1):
        result.append(am.dataFrame['measurement_up_current_current_max'].values[i])

    else:
        # search = am.dataFrame['measurement_up_current'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        # search_pot = am.dataFrame['measurement_up_potential'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        search = am.dataFrame['measurement_up_current'].values[i][(am.dataFrame['measurement_up_potential'].values[i]>0.08)& (am.dataFrame['measurement_up_potential'].values[i]<0.5)]
        print(search.max())
        result.append(search.max())
r = 0.1
y_combined = r * np.abs(np.asarray(integral)) / np.max(np.abs(np.asarray(integral))) + (1-r) * np.asarray(result) / np.max(np.asarray(result))
##
matrix=np.zeros((2,42))
matrix[0,:]=y_combined
matrix[1,:]=y
##
y_peak_result =  [np.average(result[0:4]) ,
                     np.average(result[4:8]),
                     np.average(result[8:13]),
                     np.average(result[13:16]) ,
                     np.average(result[16:21]),
                     np.average(result[21:26]) ,
                     np.average(result[26:29]) ,
                     np.average(result[29:36]) ,
                     np.average(result[36:39]) ,
                     np.average(result[39:42])
                     ]
#y_predict_mean=np.asarray(y_average_result)
y_standard_dev  =   [np.std(y_combined[0:4]) ,
                     np.std(y_combined[4:8]),
                     np.std(y_combined[8:13]),
                     np.std(y_combined[13:16]) ,
                     np.std(y_combined[16:21]) ,
                     np.std(y_combined[21:26]) ,
                     np.std(y_combined[26:29]) ,
                     np.std(y_combined[29:36]) ,
                     np.std(y_combined[36:39]),
                     np.std(y_combined[39:42])
                     ]
y_standard_dev_predict=np.asarray(y_standard_dev)
##
min=np.min(y_predict_mean)-4*y_standard_dev_predict[0]
max=np.max(y_standard_dev_predict)+4*y_standard_dev_predict[9]
t1 = np.arange(min, max, 0.01)
##
y_test=[0, 0.001,0.003,0.01,0.03,0.1,0.3,1,3,10]
##
overlap=[]
for i in range(0,len(y_standard_dev_predict)-1):
    min=y_predict_mean[i]-4*y_standard_dev_predict[i]
    max=y_predict_mean[i+1]+4*y_standard_dev_predict[i+1]
    t1 = np.arange(min, max,step=0.0001)
    plt.figure()
    plt.plot(t1,norm.pdf(t1,y_predict_mean[i],y_standard_dev_predict[i]),label=str(y_test[i]))
    plt.plot(t1,norm.pdf(t1,y_predict_mean[i+1],y_standard_dev_predict[i+1]),label=str(y_test[i+1]))
    plt.legend()
    plt.show()
    overlap.append(NormalDist(mu=y_predict_mean[i], sigma=y_standard_dev_predict[i]).overlap(NormalDist(mu=y_predict_mean[i+1], sigma=y_standard_dev_predict[i+1])))


##
import seaborn as sns
evaluation_metric_unscaled= r * np.abs(np.asarray(integral))  + (1-r) * np.asarray(result)
evaluation_metric_scaled= r * np.abs(np.asarray(integral)) / np.max(np.abs(np.asarray(integral))) + (1-r) * np.asarray(result) / np.max(np.asarray(result))

data=pd.DataFrame(zip(evaluation_metric_scaled,evaluation_metric_unscaled),columns=['evaluation_metric','unscaled'])
data['optical_density']=pd.Series(y)
ax = data.boxplot(column='evaluation_metric',by='optical_density', showfliers=True,positions=range(data.optical_density.unique().shape[0]))
ax.semilogy()
sns.pointplot(x='optical_density', y='evaluation_metric', data=data.groupby('optical_density', as_index=False).median(), ax=ax)

##
def regression_42(x_train,y_train):
    y_pred=np.zeros((42))
    score_pred=np.zeros((42))

    for i in range(0, len(x_train)):

        x_work = np.copy(x_train)
        y_work = np.copy(y_train)
        x_test = x_work[i, :]

        x_test = x_test.reshape((1, -1))

        x_work = np.delete(x_work, i, 0)
        print(x_work.shape)

        y_work = np.delete(y_work, i, 0)
        print(y_work.shape)
        reg = LinearRegression().fit(x_work, y_work)
        score_pred[i] = reg.score(x_work, y_work)
        y_pred[i] = reg.predict(x_test)
    score = (1 - (((y_train - y_pred) ** 2).sum()) / (((y_train - y_train.mean()) ** 2).sum()))
    return y_pred, score

##
x_train=am.dataFrame['full_current'].values
x_train=np.stack(x_train,axis=0)
y_train=np.stack(am.dataFrame['concentration'].values,axis=0)
y_pred,score=regression_42(x_train,y_train)
##
plt.figure(figsize=(8,8))
plt.scatter(y_train,y_pred,c='deeppink')
plt.yscale('log')
plt.xscale('log')

plt.plot(y_train,y_train, )
plt.xlabel('True Values', fontsize=15)
plt.ylabel('Predictions', fontsize=15)
plt.axis('equal')
plt.title('linear regression f1score: '+str(score))
plt.show()
##
both=list(zip(y,y_combined))
both =np.asarray(both)
##
plt.scatter(y_test,y_peak_result)
plt.
plt.show()