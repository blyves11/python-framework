#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 16 10:32:37 2021

@author: juli
"""
import os, sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit
import pandas as pd


from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.autolab2 import Autolab_Measurement

standard_figure_settings()

path_to_measurements = "/Volumes/jbroennim/alex_yves/Experiments_confidential/Julian Brönnimann/YB071_MS016_comparison/"



am = Autolab_Measurement()

am.add_mulitple_measurements(path_to_measurements)

cycle = plt.rcParams['axes.prop_cycle'].by_key()['color']

cmap = (cycle[0],cycle[1],cycle[1],cycle[1],cycle[0],cycle[0],cycle[2],cycle[2],cycle[3],cycle[2],cycle[2],cycle[3],cycle[4],cycle[5],cycle[6],cycle[5],cycle[2],cycle[2],cycle[6],cycle[7],cycle[7],cycle[7],cycle[8],cycle[8])
am.plot_multiple_measurements(pot_region=(-0.8, 0.2), color_list=cmap, save_name='all_VI_cut')
