from matplotlib import pyplot as plt
import pandas as pd
import trackpy as tp
import numpy as np
import seaborn as sns
import auxilliaries.plotting_library as pl

# path_csv = r"C:\work\Master_Thesis\Scripts\result\tracking_data_29_03_2023_17_53_ry_mag.csv"
path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\_Capillary\Velocity_Measurements\Capillary_Velocity.xlsx'
# path_xlsx = r'C:\work\Master_Thesis\Data\Velocity_Capillary\Capillary_Velocity.xlsx'


def mean_series(path):
    df = pd.read_excel(path).fillna('')
    # df_string = df[['Material_Top', 'Material_Bottom']]
    return df.groupby(['Series', 'Material_Top', 'Material_Bottom']).mean()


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
    # df = pd.read_excel(path)
    df = mean_series(path)

    # transforms data
    column_list = []
    y_list =[]
    for i in range (10,51,5):
        column_list.append('t_' + str(i) + 'mm_s')
        y_list.append(i)

    df_noindex = df.reset_index(drop=True)
    df_data = df_noindex[column_list].T

    spez_list = ['Cleaned', 't0_PC_s', 't_PC_h', 'height_um', 'width_mm']
    parse_list = ['C', 't0_s', 'PC_h', 'um', 'mm']
    label_list = [''] * len(df)

    # print(df.index[0][1], type(df.index[0]))

    # generate labels
    for k in range(len(df)):
        if df.index[k][1] == df.index[k][2]:
            label_list[k] = df.index[k][2] + '_'
        else:
            label_list[k] = df.index[k][1] + '_' + df.index[k][2] + '_'

    for column_name in list(df.columns):

        if column_name in spez_list:
            temp_df = df[column_name]
            for j in range (len(df)):
                # print(temp_df.iloc[[0,j]])
                if temp_df.iloc[[j]].values != 0:
                    label_list[j] = label_list[j] + str(float(temp_df.iloc[[j]].values))  + parse_list[spez_list.index(column_name)] + '_'


    # plot data
    for column in list(df_data.iloc[:, 8:].columns):
        sns.scatterplot(data=df_data, x=df_data[int(column)], y=y_list, markers='o', label = label_list[column])

    plt.legend(loc='lower center')

    # plt.ylabel('Velocity [mm/s]')
    plt.ylabel('Distance [mm]')
    plt.xlabel('Time [s]')
    plt.show()


# contact_angle_boxplot(path_xlsx)
capillary_velocity(path_xlsx)
print(mean_series(path_xlsx))
