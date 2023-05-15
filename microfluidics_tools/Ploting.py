from matplotlib import pyplot as plt
import pandas as pd
import trackpy as tp
import numpy as np
import seaborn as sns
import auxilliaries.plotting_library as pl
import os
from tqdm import tqdm
from win32com.client import Dispatch


# path_csv = r"C:\work\Master_Thesis\Scripts\result\tracking_data_29_03_2023_17_53_ry_mag.csv"
# path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\_Capillary\Velocity_Measurements\Capillary_Velocity.xlsx'
# path_xlsx = r'C:\work\Master_Thesis\Data\Velocity_Capillary\Capillary_Velocity.xlsx'
path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\_Capillary\Contact_Angle_Measurements\CA_Kruss_Measurement'
path_conv_folder = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\_Capillary\Contact_Angle_Measurements\CA_Kruss_Measurement\230503_CA'


def convert_strict_xml_to_spreadsheet(path):
    # converts strict open xml file to excel spreadsheet
    xl = Dispatch("Excel.Application")
    xl.Visible = False
    xl.DisplayAlerts = False
    file_list = os.listdir(path)

    for files in tqdm(file_list):
        file_path = path + '\\' + files
        wb = xl.Workbooks.Open(file_path)
        wb.SaveAs(file_path)
        wb.Close()
    xl.Quit()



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


def contact_angle_boxplot_Kruss (path, keyword = None, y_lo = 0, y_up = 150):
    # creates an array containing the path and filename of all measurement files
    filelist = []
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(".xlsx"):
                if (keyword is None) or (keyword in file):
                    temp_list = [os.path.join(root, file), file.replace('.xlsx', '')]
                    filelist.append(temp_list)

    # creates a combined dataframe from data
    df_combined = pd.DataFrame()
    for dir, name in filelist:

        # Kruss xlsx files need to be converted to normal spreadsheet .xlsx first before this function can be used
        # for this use the function convert_strict_xml_to_spreadsheet
        df = pd.read_excel(dir, sheet_name= 2, header= 2, index_col=4, engine ='openpyxl').loc[1]
        df = df.rename(columns={'CA(m) [°]': name})
        print(name + '_AVG: ', round(df[name].mean(), 1))
        df_combined = pd.concat([df_combined, df[name].reset_index(drop=True)], axis=1)

    # plot data
    plt.tight_layout()
    pl.figure_settings_documentation(colorscheme='hemetron')
    data = df_combined.to_numpy()
    mask = ~np.isnan(data)
    filtered_data = [d[m] for d, m in zip(data.T, mask.T)]
    plt.boxplot(filtered_data)

    plt.ylim([y_lo, y_up])

    plt.xticks(plt.xticks()[0], list(df_combined.columns), rotation=90)
    plt.ylabel('Degree')
    plt.tight_layout()


    plt.show()


def capillary_velocity (path, keyword = None, index = None):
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
    parse_list = ['C', 'PCt0', 'PC_h', 'um', 'mm']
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
                    if column_name == 'width_mm':
                        label_list[j] = label_list[j] + str(float(temp_df.iloc[[j]].values)) + parse_list[
                            spez_list.index(column_name)] + '_'
                    else:
                        label_list[j] = label_list[j] + str(int(temp_df.iloc[[j]].values)) + parse_list[
                            spez_list.index(column_name)] + '_'

    label_list = [sub[: -1] for sub in label_list]
    # plot data
    if index is not None:
        for column in list(df_data.iloc[:, index:index+1].columns):
            sns.scatterplot(data=df_data, x=df_data[int(column)], y=y_list, markers='o', label = label_list[column])
    else:
        for column in list(df_data.iloc[:, 0:].columns):
            sns.scatterplot(data=df_data, x=df_data[int(column)], y=y_list, markers='o', label = label_list[column])

    plt.legend(loc='lower center')

    # plt.ylabel('Velocity [mm/s]')
    plt.ylabel('Distance [mm]')
    plt.xlabel('Time [s]')
    # plt.show()


# contact_angle_boxplot(path_xlsx)
# capillary_velocity(path_xlsx)
# print(mean_series(path_xlsx))
# convert_strict_xml_to_spreadsheet(path_conv_folder)


contact_angle_boxplot_Kruss(path_xlsx, keyword= 'FC', y_lo= 0, y_up=120)



