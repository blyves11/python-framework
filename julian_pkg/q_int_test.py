
"""
JBXX (Limit Degrees of Freedom)
Limiting degree of freedom 
@athor: juli
"""
import os, sys
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
import matplotlib as mpl
from scipy.optimize import curve_fit

from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab2 import Autolab_Measurement


standard_figure_settings()
path_to_measurements = "/Users/juli/Desktop/BachelorarbeitLBB/localData/testMeasurements/OD03/"



am = Autolab_Measurement()

am.add_mulitple_measurements(path_to_measurements)


am.find_peak()

df = am.dataFrame

#for idx, stest in df.iterrows():
if True:
    stest = df.iloc[0]

    directory  =  stest.directory
    label = stest.label

    current = stest.measurement_up_current
    potential = stest.measurement_up_potential

    #Limit range of interest by using find_peak function
    vcmax = stest.v_current_max
    vcmin_pp = stest.v_current_min_pp
    icmax = stest.i_current_max

    #Range for overview and fit
    pot_range_min_fit = max(-0.2, vcmax - 1.5*(vcmin_pp-vcmax))
    pot_range_max_fit = vcmax + 1.5*(vcmin_pp-vcmax)

    x_fit_range = potential[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]
    y_fit_range = current[(potential>pot_range_min_fit) & (potential < pot_range_max_fit)]
    
    

    b = (y_fit_range[0] - y_fit_range[-1] ) / (x_fit_range.min() - x_fit_range.max())
    a = y_fit_range[0] - b * x_fit_range.min()
    
    y_fit_baselineing = y_fit_range -(a +b*x_fit_range)
    
    fig, ax = plt.subplots(1)
    ax.set_xlabel('potential in [V]')
    ax.set_ylabel('current in [mA]')
    ax.plot(x_fit_range, y_fit_range, label = 'data')
    ax.plot(x_fit_range, y_fit_baselineing, label = 'baselined data')
    ax.plot(x_fit_range, (a +b*x_fit_range), label = 'baseline', linestyle = '--', linewidth = 0.2)
    ax.legend()
    plt.show()
    
    charge = 0
    for i in range(len(y_fit_baselineing)-1):
        ci = (x_fit_range[i + 1] - x_fit_range[i]) * y_fit_baselineing[i]
        charge += (ci if ci > 0 else 0)

am.fit_F12()
        
        
        
    
    
    
    
