import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tqdm import tqdm
import os
import cv2
import trackpy as tp
import pims
from Tracking import adjust_tracking

source = r"E:\Processed_Data\231211_YC"
# source = r'F:\MA\\Processed_Data\231122_YC'
# source = r'F:\MA\\Data\231121_YC'
sub_dir = r"\noMag_Speed_1to1125\\"
# print (alldirlist)
pixel_size = 15
minmass = 9000
list_folder = [ 'Distance_Speed', 'noMag_Speed_10mm', 'noMag_Speed_20mm', 'noMag_Speed_30mm', 'noMag_Speed_50mm', 'noMag_Speed_1to1125', 'noMag_Speed_2to1125', 'noMag_Speed_10to1125']
# list_folder =['noMag_Speed', 'noMag', 'Cube5', 'Cube12P','Cube12PerpP', 'Cube12Axis', 'Cuboid10','Cuboid30', 'Cube12P_Speed', 'Cuboid10_Speed']
# adjust_tracking(0, source +sub_dir+'10x_AP_1to1125_SeraMPS_noM_4_0mms_b_f1to200_0\\' ,pixel_size, minmass)

def unique_folder (string, list_folders):
    list_unique_folders = []

    for names in list_folders:
        if string in names:
            list_unique_folders.append([names[:names.index(string)], names[names.index(string) + len(string):]])
    return list_unique_folders

def get_prefix (path, pattern = '_'):
    file_name = os.listdir(path)[0]
    return file_name[:file_name.index(pattern)]

def locate_evaluation(start_frame, end_frame, ps, m_mass, path = source, sub_folder = sub_dir):
    alldirlist = [ item for item in os.listdir(path + sub_folder)]
    folder_unique = sorted(unique_folder('_b_', alldirlist))
    replace_list = ['10x_AP_1to1125_SeraMP_', '_f1to200', '10x_AP_', '1to1125_SeraMP_', '1to1125_SeraMPS_','1to1125_SeraMPSS_',
                    '2to1125_SeraMP_', '10x_AP_1to1125_SeraMP_','2to1125_SeraMPS_','2to1125_SeraMPSS_', '4to1125_SeraMP_',
                    '10x_AP_4to1125_SeraMP_','4to1125_SeraMPS_', '4to1125_SeraMPSS_','10to1125_SeraMPS_', '10to1125_SeraMPSS_']
    df = pd.DataFrame()

    for folder in tqdm(folder_unique):
        try:
            frames_t = pims.open(path + sub_folder + '\\' + folder[0] + '_t_' + folder[1] + '\\' + '*.tif')
            frames_b = pims.open(path + sub_folder + '\\' + folder[0] + '_b_' + folder[1] + '\\'  + '*.tif')

            list_locate = []
            for index in range (start_frame, end_frame):
                f_t = tp.locate(frames_t[index], ps, invert=False, minmass=m_mass, characterize=False, engine='numba')
                f_b = tp.locate(frames_b[index], ps, invert=False, minmass=m_mass, characterize=False, engine='numba')

                list_locate.append(len(f_t) + len(f_b))

            for words in replace_list:
                folder[0] = folder[0].replace(words, "")
            df[folder[0]] = np.array(list_locate)



        except:
            print(f'problematic folder: {folder}')


    df.to_csv(path + '\\locate_' + sub_folder.replace('\\', '') + f'_size{ps}_' + f'mass{m_mass}'+ '.csv')
    print(f'mean:{df.mean()}, median:{df.median()}')
    df.hist()
    plt.xticks(rotation=90)
    plt.tight_layout()



def intensity_eval (frames, path = source, sub_folder = sub_dir, save=True):
    alldirlist = [ item for item in os.listdir(path + sub_folder)]
    folder_unique = sorted(unique_folder('_b_', alldirlist))
    replace_list = ['10x_AP_1to1125_SeraMP_', '_f1to200', '10x_AP_', '1to1125_SeraMP_', '1to1125_SeraMPS_',
                    '2to1125_SeraMP_', '10x_AP_1to1125_SeraMP_','2to1125_SeraMPS_', '4to1125_SeraMP_',
                    '10x_AP_4to1125_SeraMP_','4to1125_SeraMPS_']
    df = pd.DataFrame()
    #
    for folder in tqdm(folder_unique):
        try:
            list_intensities = []
            for i in range (11, frames):

                It = cv2.imread(path + sub_folder + '\\' + folder[0] + '_t_' + folder[1] + '\\' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
                Ib = cv2.imread(path + sub_folder + '\\' + folder[0] + '_b_' + folder[1] + '\\' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)

                # top = np.array(It).astype(np.uint16)
                # bottom = np.array(Ib).astype(np.uint16)
                top = np.array(It)
                bottom = np.array(Ib)
                combined = np.concatenate((top, bottom), axis=0)

                # list_intensities.append(np.invert(np.mean(combined).astype(np.uint16)))
                list_intensities.append(np.mean(combined))
            #    print(np.mean(back))
            for words in replace_list:
                folder[0] = folder[0].replace(words, "")
            df[folder[0]] = np.array(list_intensities)

        except:
            print(f'problematic folder: {folder}')
    #
    if save:
        df.to_csv(path + '\\' + sub_folder.replace('\\', '') + '.csv')
    # df = pd.read_csv(r'E:\Processed_Data\231002_YC\no_magnet.csv', index_col=0)
    # print(df)
    # df.boxplot()
    # plt.ylim([0,0.3])
    plt.xticks(rotation=90)
    plt.tight_layout()
    # plt.show()





# for folder in list_folder:
#      intensity_eval(200, path = source, sub_folder = f'\{folder}\\')
dates = ['231204_YC', '231206_YC','231211_YC']
# dates = ['231127_YC','231122_YC','231121_YC','231117_YC','231115_YC']
for date in dates:
   for folder in list_folder:
    locate_evaluation(0,189,ps=pixel_size,m_mass=minmass, path = f'E:\Processed_Data\{date}', sub_folder=f'\{folder}\\')

