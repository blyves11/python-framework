from matplotlib import pyplot as plt
import pandas as pd
import trackpy as tp
import numpy as np
import seaborn as sns
import auxilliaries.plotting_library as pl

# path_csv = r"C:\work\Master_Thesis\Scripts\result\tracking_data_29_03_2023_17_53_ry_mag.csv"
path_xlsx = r'C:\work\Master_Thesis\Data\Contact_Angle\Contact Angle Measurement.xlsx'
# path_xlsx = r'C:\work\Master_Thesis\Data\Velocity_Capillary\Capillary_Velocity.xlsx'

def streamline_plot(path, filter_value):
    t = pd.read_csv(path)

    t1 = tp.filter_stubs(t, filter_value)
    plt.figure()
    tp.plot_traj(t1)
    plt.show()

def contact_angle_boxplot (path):
    df = pd.read_excel(path)
    # print(list(df['CA_PET']))
    # for columns in list(df.columns):
    df = df[df.columns[1:]]
    plt.tight_layout()

    pl.figure_settings_documentation(colorscheme='hemetron')
    # pl.standard_figure_settings()
    df.boxplot()

    plt.ylim([0,100])

    print(df.mean(axis=0))
    plt.xticks(rotation=90)
    plt.ylabel('Degree')
    plt.tight_layout()
    # plt.boxplot(['CA_ITO', df['CA_ITO'].values.tolist()])

    plt.show()

def capillary_velocity (path):
    df = pd.read_excel(path)
    x = df['Distance_mm']
    y = df.iloc[ : , 1:]
    # df_shift = df.shift(periods=1, fill_value=0)
    # df = df - df_shift
    # df_y = df.iloc[ : , 1:]
    # distance_i = df['Distance_mm']

    # print(df_y)
    # print(df.groupby(axis=1).mean())


    for columns in list(y.columns):

        # df_y[columns + '_velocity'] = distance_i/df_y[columns]
        y[columns + '_velocity_2'] = x/y[columns]
        # sns.lineplot(data = df, x=x , y=df_y[columns + '_velocity'], markers='o')
        # sns.lineplot(data=df, x=x, y=y[columns + '_velocity_2'], markers='o')
        sns.lineplot(data=df, x=y[columns], y=x, markers='o')
    print(y)
    # plt.ylabel('Velocity [mm/s]')
    plt.xlabel('Distance [mm]')
    plt.xlabel('Time [s]')
    plt.show()


contact_angle_boxplot(path_xlsx)
# capillary_velocity(path_xlsx)

