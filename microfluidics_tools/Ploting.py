from matplotlib import pyplot as plt
import pandas as pd
import trackpy as tp
import numpy as np
import auxilliaries.plotting_library as pl
import os
from tqdm import tqdm
from win32com.client import Dispatch


# path_csv = r"C:\work\Master_Thesis\Scripts\result\tracking_data_29_03_2023_17_53_ry_mag.csv"
# path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\_Capillary\Velocity_Measurements\Capillary_Velocity.xlsx'
# path_xlsx = r'C:\work\Master_Thesis\Data\Velocity_Capillary\Capillary_Velocity.xlsx'
path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\230503_Contact_Angle_Measurements\CA_Kruss_Measurement'
# path_xlsx = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\_Capillary\Contact_Angle_Measurements\CA_Camera_Measurement\Contact Angle Measurement.xlsx'
path_conv_folder = r'Z:\alex_yves\Experiments_confidential\_Microfluidics\magetic separation\230503_Contact_Angle_Measurements\CA_Kruss_Measurement\230612_CA'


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
    bx = plt.boxplot(filtered_data, labels= list(df_combined.columns), patch_artist= True)

    plt.ylim([y_lo, y_up])
    if len(list(df_combined.columns)) != 1:
        list_colors = pl.generate_color_gradient(list(df_combined.columns), start_color = None, end_color= None)
    else:
        list_colors = ['darkred']
    for i in range (len(list(df_combined.columns))):
        plt.setp(bx['boxes'][i], color=list_colors[i])

    # print the mean and std in boxplot
    mean = df_combined.mean(axis = 0)
    std = df_combined.std(axis=0)
    plt.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)
    for j, line in enumerate(bx['medians']):
        x, y = line.get_xydata()[1]
        text = ' avg={:.0f}\n std={:.0f}'.format(mean[j], std[j])
        plt.annotate(text, xy=(x, y), fontsize=8)

    plt.legend(bx["boxes"], list(df_combined.columns), bbox_to_anchor=(1.1, 1.05), fontsize="11")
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
    plt.tight_layout()
    pl.figure_settings_documentation()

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

    # creates unique entries
    unique_val = set(label_list)
    for x in unique_val:
        number = 0
        for n in range(0, len(label_list)):
            if label_list[n] == x:
                number += 1
                if number >= 2:
                    label_list[n] += str(number)

    # filter by keyword
    for column_num in list(df_data.columns):
        df_data = df_data.rename(columns={ df_data.columns[column_num]: label_list[column_num] })

    df_combined = pd.DataFrame()
    if keyword is not None:
        label_list.clear()
        for column_name_2 in list(df_data.columns):
            if keyword in column_name_2:
                df_combined = pd.concat([df_combined, df_data[column_name_2]], axis=1)
                label_list.append(column_name_2)

    # plot data
    for column in list(df_combined.iloc[:, 0:].columns):
        # sns.scatterplot(data=df_combined, x=df_combined[column], y=y_list, markers='o',
        #                label = label_list[df_combined.columns.get_loc(column)])
        plt.plot(df_combined[column], y_list, label = label_list[df_combined.columns.get_loc(column)], linestyle ='-',
                 linewidth = 1.2)

    plt.legend( loc = 'lower right', fontsize="10")
    # plt.ylabel('Velocity [mm/s]')
    plt.ylabel('Distance [mm]')
    plt.xlabel('Time [s]')
    plt.tight_layout()
    # plt.show()


# contact_angle_boxplot(path_xlsx)
# capillary_velocity(path_xlsx, keyword = 'PETs_80um_1.5')
# print(mean_series(path_xlsx))
# convert_strict_xml_to_spreadsheet(path_conv_folder)


# contact_angle_boxplot_Kruss(path_xlsx, keyword= 'Su8', y_lo= 0, y_up=120)



