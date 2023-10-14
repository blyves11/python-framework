import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
import pandas as pd
from tqdm import tqdm
import os
import cv2
from skimage import filters

source = r"E:\Processed_Data\231013_YC"
sub_dir = r"\Cube5\\"
# print (alldirlist)

def unique_folder (string, list_folders):
    list_unique_folders = []

    for names in list_folders:
        if string in names:
            list_unique_folders.append([names[:names.index(string)], names[names.index(string) + len(string):]])
    return list_unique_folders


def intensity_eval (frames, path = source, sub_folder = sub_dir, save=True):
    alldirlist = [ item for item in os.listdir(path + sub_folder)]
    folder_unique = sorted(unique_folder('_b_', alldirlist))
    replace_list = ['10x_AP_1to1125_SeraMP_', '_f1to200', '10x_AP_', '1to1125_SeraMP_']
    df = pd.DataFrame()

    #
    for folder in tqdm(folder_unique):
        try:

            list_intensities = []
            for i in range (3, frames):

                It = Image.open(path + sub_folder + '\\' + folder[0] + '_t_' + folder[1] + '\\' + str(i) + '.tif')
                Ib = Image.open(path + sub_folder + '\\' + folder[0] + '_b_' + folder[1] + '\\' + str(i) + '.tif')
                top = np.array(It).astype(np.uint16)
                bottom = np.array(Ib).astype(np.uint16)
                combined = np.concatenate((top, bottom), axis=0)

                list_intensities.append(np.invert(np.mean(combined).astype(np.uint16)))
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


def merge_video(path_top, path_bottom, blockSize, C , window_size, k, frames = 50, method = '', map = False, map_source = False):

    # Use list comprehension and zip to compare characters
    common_characters = [char1 for char1, char2 in zip(path_top, path_bottom) if char1 == char2]

    # Join the common elements back into a path string

    save_dir = ''.join(common_characters) + f'_combined_{method}'
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    for i in tqdm(range(3, frames)):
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
            else:
                binary_image = mask

        else:
            binary_image = combined
            # print('no thresholding applied')


        # Image.fromarray(binary_image.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')
        Image.fromarray(binary_image).save(str(save_dir) + '\\' + str(i) + '.tif')
        # cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', combined)


list_Bs = [7,9,11,13]
list_C =[-2,2,5,7]
list_window = [15]
k_list = [0.001, 0.01,0.1,1]
# for k in k_list:
#     merge_video(r'E:\Processed_Data\231006_YC\Cube12P\10x_AP_cube12_1to1125_SeraMP_Pole_M_1_0mms_t_f1to300_1',
#                r'E:\Processed_Data\231006_YC\Cube12P\10x_AP_cube12_1to1125_SeraMP_Pole_M_1_0mms_b_f1to300_1', blockSize=9, C=7,
#                 window_size=15, k = k, method='sauvola', frames=50, map = True)

intensity_eval(200)
