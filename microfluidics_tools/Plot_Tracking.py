import pandas as pd
import trackpy as tp

path_csv = r"C:\work\Master_Thesis\Scripts\result\tracking_data_29_03_2023_16_50.csv"

t = pd.read_csv(path_csv)

t1 = tp.filter_stubs(t, 250)

