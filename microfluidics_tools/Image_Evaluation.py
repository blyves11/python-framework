import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
import pandas as pd
from tqdm import tqdm
import os
import cv2
from skimage import filters
import re


source = r"E:\Processed_Data\231117_YC"
sub_dir = r"\Cuboid10_Speed\\"
# print (alldirlist)

def unique_folder (string, list_folders):
    list_unique_folders = []

    for names in list_folders:
        if string in names:
            list_unique_folders.append([names[:names.index(string)], names[names.index(string) + len(string):]])
    return list_unique_folders

def get_prefix (path):
    file_name = os.listdir(path)[0]
    return file_name[:file_name.index('_')]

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
    df.boxplot()
    # plt.ylim([0,0.3])
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()


def merge_video(path_top, path_bottom, blockSize=9, C=7, window_size=15, k = 0.008, frames = 50, method = '',
                map = False, map_source = False, channel_width = 1.8, px_to_mm = 1635):

    if channel_width < 2.5:
        px = int((2.5 - channel_width)*px_to_mm/2)
    else:
        px = 0

    # Use list comprehension and zip to compare characters
    common_characters = [char1 for char1, char2 in zip(path_top, path_bottom) if char1 == char2]

    # Join the common elements back into a path string

    save_dir = ''.join(common_characters) + f'_combined_{method}'
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    path_top_0 = path_top.replace('Processed_Data', 'Data')
    path_top_0 = path_top_0[:path_top_0.index('_f')]
    path_bottom_0 = path_bottom.replace('Processed_Data', 'Data')
    path_bottom_0 = path_bottom_0[:path_bottom_0.index('_f')]
    prefix_top = get_prefix(path_top_0)
    prefix_bottom = get_prefix(path_bottom_0)

    for i in tqdm(range(5, frames)):
        top = cv2.imread(path_top + '\\' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
        bottom = cv2.imread(path_bottom + '\\' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
        combined = np.concatenate((top, bottom), axis=0)

        if method == 'sauvola':
            image_float = combined.astype(float) / 65535
            thresholded_image = filters.threshold_sauvola(image_float, window_size=window_size, k=k)

            # Convert the thresholded image to a binary image
            binary_mask = combined > thresholded_image * 65535
            if map:
                grayscale_8bit = cv2.normalize(combined, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)

                binary_image = cv2.cvtColor(grayscale_8bit, cv2.COLOR_GRAY2BGR)
                binary_image[binary_mask == 0] = [255, 0, 0]
            else:
                binary_image = (binary_mask * 65535).astype(np.uint16)

        elif method == 'gauss':
            combined_8bit = cv2.normalize(combined, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
            mask = cv2.adaptiveThreshold(combined_8bit, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY, blockSize, C)

            if map:
                binary_image = cv2.cvtColor(combined_8bit, cv2.COLOR_GRAY2BGR)
                binary_image[mask == 0] = [255, 0, 0]

            elif map_source:

                top_source = cv2.imread(path_top_0 + '\\' + prefix_top + '_' + str(i-2) + '.tif', cv2.IMREAD_UNCHANGED)
                top_source = top_source[0:-px]
                bottom_source = cv2.imread(path_bottom_0 + '\\' + prefix_bottom + '_' + str(i-2) + '.tif', cv2.IMREAD_UNCHANGED)
                bottom_source = bottom_source[px:2048]
                combined_source = np.concatenate((top_source, bottom_source), axis=0)
                combined_source = cv2.normalize(combined_source, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
                binary_image = cv2.cvtColor(combined_source, cv2.COLOR_GRAY2BGR)

                binary_image[mask == 0] = [255, 0, 0]

            else:
                binary_image = mask

        else:
            binary_image = combined
            # print('no thresholding applied')


        # Image.fromarray(binary_image.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')
        Image.fromarray(binary_image).save(str(save_dir) + '\\' + str(i) + '.tif')
        # cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', combined)

def plot_intensities(path):
    df = pd.read_csv(path , index_col=0)
    df.boxplot()

    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.show()


def plot_mean (path):
    df = pd.read_csv(path, index_col=0)
    strings = list(df.columns)
    pattern = r'(\d+\_\d+)'

    # Extract the numbers from the strings
    for s in strings:
        match = re.search(pattern, s)
        if match:
            number = float(match.group(1).replace('_', '.'))
            # print(f"Original string: {s}, Extracted number: {number}")
        else:
            print(f"No match found in the string: {s}")

        # plt.scatter([number]*len(df.iloc[:,strings.index(s)]), df.iloc[:,strings.index(s)])
        plt.errorbar(number, df[s].mean(), yerr=df[s].std(), fmt='o', color = 'darkred')

    top_level_folder = os.path.basename(os.path.abspath(os.path.join(path, os.pardir)))[:-3]
    file_name = os.path.splitext(os.path.basename(path))[0]
    plt.title(f'{file_name}_{top_level_folder}')
    plt.xlabel('mm/s')
    plt.ylabel('Intensity')

def plot_mean_distance (path):
    df = pd.read_csv(path, index_col=0)
    strings = list(df.columns)
    pattern = r'(\d+\.\d+)'
    # Extract the numbers from the strings
    for s in strings:
        match = re.search(pattern, s)
        if match:
            number = float(match.group(1))
            # print(f"Original string: {s}, Extracted number: {number}")
        else:
            print(f"No match found in the string: {s}")

        # plt.scatter([number]*len(df.iloc[:,strings.index(s)]), df.iloc[:,strings.index(s)])
        plt.errorbar(number, df[s].mean(), yerr=df[s].std(), fmt='o', color = 'darkred')

    top_level_folder = os.path.basename(os.path.abspath(os.path.join(path, os.pardir)))[:-3]
    file_name = os.path.splitext(os.path.basename(path))[0]
    plt.title(f'{file_name}_{top_level_folder}')
    plt.xlim([2.5,6])
    plt.xlabel('mm')
    plt.ylabel('Intensity')

def plot_multi (list_path):
    fig, ax = plt.subplots(1)

    for path in list_path:
        df = pd.read_csv(path, index_col=0)
        strings = list(df.columns)
        pattern = r'(\d+\_\d+)'

        R = np.linspace(1, 0, len(list_path))
        G = np.linspace(0.1, 0.6, len(list_path))
        B = np.linspace(0, 1, len(list_path))

        file_name = os.path.splitext(os.path.basename(path))[0]

        # Extract the numbers from the strings
        for s in strings:
            match = re.search(pattern, s)
            if match:
                number = float(match.group(1).replace('_', '.'))
                # print(f"Original string: {s}, Extracted number: {number}")
            else:
                print(f"No match found in the string: {s}")

            # plt.scatter([number]*len(df.iloc[:,strings.index(s)]), df.iloc[:,strings.index(s)])
            ax.errorbar(number, df[s].mean(), yerr=df[s].std(), fmt='o', color = [R[list_path.index(path)], G[list_path.index(path)], B[list_path.index(path)]])
        top_level_folder = os.path.basename(os.path.abspath(os.path.join(path, os.pardir)))[:-3]
        ax.lines[-1].set_label(f'{file_name}_{top_level_folder}')
        # plot.set_label(file_name)

    ax.legend()
    ax.set_xlabel('mm/s')
    ax.set_ylabel('Intensity')


def multi_mean(base_path, list_dates, list_csv):
    fig, ax = plt.subplots(1)

    for csv in list_csv:
        df_combined = pd.DataFrame()
        for dates in list_dates:
            path = f'{base_path}\\{dates}\\{csv}.csv'
            df = pd.read_csv(path, index_col=0)
            df_combined = pd.concat([df_combined, df.mean().to_frame().T], ignore_index=True)

        R = np.linspace(1, 0, len(list_csv))
        G = np.linspace(0.1, 0.6, len(list_csv))
        B = np.linspace(0, 1, len(list_csv))

        file_name = os.path.splitext(os.path.basename(path))[0]

        # Extract the numbers from the strings
        strings = list(df_combined.columns)
        pattern = r'(\d+\_\d+)'
        speeds = []
        for s in strings:
            match = re.search(pattern, s)
            if match:
                speeds.append(float(match.group(1).replace('_', '.')))
                # print(f"Original string: {s}, Extracted number: {number}")
            else:
                print(f"No match found in the string: {s}")

        print(df_combined.std())

        ax.errorbar(speeds, df_combined.mean(), yerr=df_combined.std(),
                                        color=[R[list_csv.index(csv)], G[list_csv.index(csv)], B[list_csv.index(csv)]], capsize= 5)


        ax.lines[-1].set_label(f'{file_name}')

    ax.legend()
    ax.set_xlabel('mm/s')
    ax.set_ylabel('Intensity')



# list_Bs = [7,9,11,13]
# list_C =[-2,2,5,7]
# list_window = [15]
# k_list = [0.008]
# for k in k_list:
#     merge_video(r'E:\Processed_Data\231013_YC\noMag\10x_AP_1to1125_SeraMP_noM_0_5mms_t_f1to200_0',
#                r'E:\Processed_Data\231013_YC\noMag\10x_AP_1to1125_SeraMP_noM_0_5mms_b_f1to200_0', blockSize=9, C=7,
#                 window_size=15, k = 0.008, method='gauss', frames=50, map = False, map_source=True)
#
# merge_video(f'{source}\\Cuboid10_Speed\\10x_AP_cuboid_4to1125_SeraMP_Pole_M_4_0mms_t_f1to200_0',
#             f'{source}\\Cuboid10_Speed\\10x_AP_cuboid_4to1125_SeraMP_Pole_M_4_0mms_b_f1to200_0', frames=150)



#intensity_eval(200)
# plot_intensities(r'E:\Processed_Data\231025_YC\Noise.csv')
# plot_mean(r'D:\_Microfluidics\_Magnetic_Separation\Processed_Data\231030_YC\\' + sub_dir[:-2] + '.csv' )
#plot_mean(source + sub_dir[:-2] + '.csv')
# plot_mean_distance(source + sub_dir[:-2] + '.csv')
# 'noMag_Speed', 'noMag', 'Cube5', 'Cube12P','Cube12PerpP', 'Cube12Axis', 'Cuboid10','Cuboid30', 'Cube12P_Speed', 'Cuboid10_Speed'
list_csv = ['Cube12P', 'Cuboid10','Cube12P_Speed', 'Cuboid10_Speed']
list_dates = ['231117_YC', '231115_YC', '231113_YC']
multi_mean(r'E:\Processed_Data', list_dates, list_csv)

list_path_csv = []
source2 = source.replace('231107_YC', '231103_YC')
source3 = source.replace('231107_YC', '231106_YC')

for csv in list_csv:
   list_path_csv.append(f'{source}\\{csv}.csv')
   #list_path_csv.append(f'{source2}\\{csv}.csv')
   #list_path_csv.append(f'{source3}\\{csv}.csv')


#plot_multi(list_path_csv)
# plt.title('Orientation')
plt.show()
