##
import numpy as np
#import tensorflow as tf
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from git_clone.auxilliaries_pkg.auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines
from git_clone.data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
from git_clone.data_analysis_pkg.data_analysis._autolab2_add import add_data_measurement
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.svm import NuSVR
from sklearn.pipeline import make_pipeline
from scipy.stats import norm
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from statistics import NormalDist
from sklearn.ensemble import ExtraTreesClassifier


# 0.2112995473337106
am = Autolab_Measurement()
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
y_class=[0,0,0,0,1,1,1,1,2,2,2,2,2,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,7,7,7,7,7,7,7,8,8,8,9,9,9]
print(len(y_class))

y_test=[0, 0.001,0.003,0.01,0.03,0.1,0.3,1,3,10]



#add labeled datapoint to autolab measurement object
def add_data_points(data):

    for name,label  in data:
        directory = basedir +  'Strip' + str(name)+ '\\'

        #am.add_currents(directory,label)
        am.add_data_measurement(directory,'measurement(3).txt',str(name),concentration=label)

#give out the training data and labels as np array for machine learning
def get_training_data(self,flag):

    if flag=='current_val':
        x_data=np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,flag])))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame.loc[sample,flag]
            currs=currs.flatten()
            x_data[sample,:]= currs

    elif flag=='measurement_up_current':


        x_data = np.zeros((len(self.dataFrame),len(self.dataFrame.loc[1,flag])))

        for sample in range(0,len(self.dataFrame)):

            currs=self.dataFrame[flag].values[sample]
            x_data[sample,:]=currs
    y_data= np.copy(self.dataFrame['concentration'].values)
    return x_data,y_data
#plots predictions of unseen samples against their true value
def plot_prediction_and_true_value(matrix):
    x_data = list(range(len(matrix[0,:])))
    plt.figure()
    plt.scatter(x_data, matrix[0,:], c='r', label='prediction')
    plt.scatter(x_data,matrix[1,:],c='b',label='true concentration')
    plt.xlabel('sample')
    plt.ylabel('concentration')
    plt.title('Linear regression prediction all features')
    plt.legend()
    #plt.semilogy()
    plt.show()

# run PCA on dataset
def run_PCA(x_train,components):
    pca=PCA(n_components=components)
    new_features=pca.fit_transform(x_train)
    return new_features

#one out regression for all 42 to sample
def regression_42(x_train,y_train):
    y_pred=np.zeros((42))
    score_pred=np.zeros((42))

    for i in range(0,len(x_train)):
        x_work=np.copy(x_train)
        y_work=np.copy(y_train)
        x_test=x_work[i,:]


        x_test=x_test.reshape((1,-1))

        x_work=np.delete(x_work,i,0)
        print(x_work.shape)

        y_work=np.delete(y_work,i,0)
        print(y_work.shape)
        reg = LinearRegression().fit(x_work,y_work)
        score_pred[i]=reg.score(x_work,y_work)
        y_pred[i]=reg.predict(x_test)
    score=(1-(((y_train - y_pred)** 2).sum())/(((y_train - y_train.mean()) ** 2).sum()))
    return y_pred, score_pred, score
#svm regression performs badly gives out mean for every sample
def support_vector_regression(x_train,y_train):
    y_pred=np.zeros((42))
    score_pred=np.zeros((42))

    for i in range(0,len(x_train)):
        x_work=np.copy(x_train)
        y_work=np.copy(y_train)
        x_test=x_work[i,:]


        x_test=x_test.reshape((1,-1))

        x_work=np.delete(x_work,i,0)


        y_work=np.delete(y_work,i,0)
        regr = make_pipeline(NuSVR(C=1.0, nu=0.1))
        regr.fit(x_work,y_work)

        score_pred[i]=regr.score(x_work,y_work)
        y_pred[i]=regr.predict(x_test)
    score=(1-(((y_train - y_pred)** 2).sum())/(((y_train - y_train.mean()) ** 2).sum()))
    return y_pred, score_pred, score

data=list(zip(names1, y_class))
add_data_points(data)
x_train,y_train=get_training_data(am,'measurement_up_current')
##

##

plot_prediction_and_true_value(matrix)


##
x_new=run_PCA(x_train,42)
print(x_new.shape)
##
def MLP_class(self,y_class):

    x_train,y_train=get_training_data(am,'measurement_up_current')
    y_train=np.asarray(y_class)
    y_pred=np.zeros((42))


    for i in range(0,len(x_train)):
        x_work=np.copy(x_train)
        y_work=np.copy(y_train)
        x_test=x_work[i,:]
        x_test=x_test.reshape((1,-1))
        x_work=np.delete(x_work,i,0)
        y_work=np.delete(y_work,i,0)
        clf = MLPClassifier((20,20)).fit(x_work, y_work)
        y_pred[i]=clf.predict(x_test)

    score=(1-(((y_train - y_pred)** 2).sum())/(((y_train - y_train.mean()) ** 2).sum()))
    return y_pred,score
##
prediction,main_score=MLP_class(am,y_class)
matrix=np.zeros((2,42))
matrix[0,:]=prediction
matrix[1,:]=am.dataFrame['concentration'].values
##
prediction,ind_score,main_score=regression_42(x_train,y_train)
matrix=np.zeros((2,42))
matrix[0,:]=prediction
matrix[1,:]=y_train

##
plot_prediction_and_true_value(matrix)
##
am.find_peak_general(cutoff = 0.3)
result = []
counter=0

for i in range(len(y)):
    if (am.dataFrame['measurement_up_current_current_max'].values[i] != -1):
        result.append(am.dataFrame['measurement_up_current_current_max'].values[i])
        if i==41:
            plt.scatter(am.dataFrame['measurement_up_potential'].values[i],am.dataFrame['measurement_up_current'].values[i])
            plt.title(i)
            plt.show()
    else:
        if i>14:
            plt.figure()
            plt.scatter(am.dataFrame['measurement_up_potential'].values[i],am.dataFrame['measurement_up_current'].values[i])
            plt.title(i)
            plt.show()


        # search = am.dataFrame['measurement_up_current'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        # search_pot = am.dataFrame['measurement_up_potential'].values[i][am.dataFrame['measurement_up_potential'].values[i]<0.1]
        search = am.dataFrame['measurement_up_current'].values[i][(am.dataFrame['measurement_up_potential'].values[i]>0.08)& (am.dataFrame['measurement_up_potential'].values[i]<0.5)]
        print(search.max())
        result.append(search.max())
##

##
y_average_result =  [np.average(result[0:4])*10**(6),
                     np.average(result[4:8])*10**(6),
                     np.average(result[8:13])*10**(6),
                     np.average(result[13:16])*10**(6),
                     np.average(result[16:21])*10**(6),
                     np.average(result[21:26])*10**(6),
                     np.average(result[26:29])*10**(6),
                     np.average(result[29:36])*10**(6),
                     np.average(result[36:39])*10**(6),
                     np.average(result[39:42])*10**(6)
                     ]
y_average_result=np.asarray(y_average_result)
y_standard_dev  =   [np.std(result[0:4])*10**(6),
                     np.std(result[4:8])*10**(6),
                     np.std(result[8:13])*10**(6),
                     np.std(result[13:16])*10**(6),
                     np.std(result[16:21])*10**(6),
                     np.std(result[21:26])*10**(6),
                     np.std(result[26:29])*10**(6),
                     np.std(result[29:36])*10**(6),
                     np.std(result[36:39])*10**(6),
                     np.std(result[39:42])*10**(6)
                     ]
y_standard_dev=np.asarray(y_standard_dev)

##

min=np.min(y_average_result)-4*y_standard_dev[0]/y_average_result[0]
max=np.max(y_average_result)+4*y_standard_dev[9]/y_average_result[9]
t1 = np.arange(min, max, 0.01)
##
overlap=[]
for i in range(5,len(y_standard_dev)):
    plt.plot(t1,norm.pdf(t1,y_average_result[i],y_standard_dev[i]),label=str(y_test[i]))
    overlap.append(NormalDist(mu=y_average_result[i], sigma=y_standard_dev[i]).overlap(NormalDist(mu=y_average_result[i-1], sigma=y_standard_dev[i-1])))
plt.title('normal_distributions with scaled standard_deviation')
plt.legend()
plt.show()

##
min=np.min(y_average_result)-4*y_standard_dev[0]/y_average_result[0]
max=np.max(y_average_result)+4*y_standard_dev[5]/y_average_result[5]
t1 = np.arange(min, max, 0.01)

##
TOP_FEATURES = 15
forest = ExtraTreesClassifier(n_estimators=42, max_depth=10, random_state=1)
x_train, y_train= get_training_data(am,'measurement_up_current')
##
y_train[y_train<5]=0

y_train[y_train>4]=1

##
y_train=y_train.astype('int')
forest.fit(x_train, y_train)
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

prediction,ind_score,main_score=regression_42(x_smol,y_train)
matrix=np.zeros((2,42))
matrix[0,:]=prediction
matrix[1,:]=y_train


##
plot_prediction_and_true_value(matrix)
##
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
x_smol=normalize(x_smol)
for step in range(2,10):
    x_train, y_train= get_training_data(am,'measurement_up_current')
    y_train[y_train<step]=0
    y_train[y_train>step-1]=1
    y_train=y_train.astype('int')

    prediction,ind_score=logistic_reg(x_smol,y_train)
    matrix=np.zeros((2,42))
    matrix[0,:]=prediction
    matrix[1,:]=y_train
    plot_prediction_and_true_value(matrix)
##
one=[4.9,6.2,8.2]
two=[3,6.1,6.1]
three=[6.5,8.5,6.1]
one= np.asarray(three)
result=np.std(three)

