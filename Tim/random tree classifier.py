##
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from git_clone.data_analysis_pkg.data_analysis.autolab2 import Autolab_Measurement
from scipy.stats import norm
from statistics import NormalDist
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
from sklearn.model_selection import KFold
amdatafram = open("classification_data.txt", "rb")
data = pickle.load(amdatafram)
amdatafram.close()

x_data = np.zeros((len(data),len(data.loc[1,'complete_current'])))
for sample in range(0,len(data)):
    currs=data['complete_current'].values[sample]
    x_data[sample,:]=currs
y_data=data['concentration'].values
y_data[y_data<2.5]=0
y_data[y_data>2.0]=1
kf = KFold(n_splits=10)
scores=[]
for train_index, test_index in kf.split(x_data):
    print("TRAIN:", train_index, "TEST:", test_index)
    X_train, X_test = x_data[train_index], x_data[test_index]
    y_train, y_test = y_data[train_index], y_data[test_index]
    clf = RandomForestClassifier(n_estimators=500)
    clf.fit(X_train,y_train)
    score=clf.score(X_test,y_test)
    scores.append(score)
print(scores)
print(np.average(scores))

print(score)

