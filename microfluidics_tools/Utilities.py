import os
import numpy as np
from PIL import Image
import cv2
from skimage import filters
from tqdm import tqdm
import scipy

def get_prefix (path, pattern = '_'):
    file_name = os.listdir(path)[0]
    return file_name[:file_name.index(pattern)]

def copy_dir(source_directory , destination_directory):

    # Ensure the destination directory exists, create it if necessary
    if not os.path.exists(destination_directory):
        os.makedirs(destination_directory)

    # Walk through the source directory and copy its structure
    for root, directories, _ in os.walk(source_directory):
        for directory in directories:
            #directory = directory.replace('MP', 'MPS')
            source_dir = os.path.join(root, directory)
            destination_dir = os.path.join(destination_directory, os.path.relpath(source_dir, source_directory))

            # Create the corresponding directory structure in the destination directory
            os.makedirs(destination_dir, exist_ok=True)

    print("Folder names copied successfully.")

def resistance_rectangle (L, w,h, mu=0.001):
        return 12*mu*L/(w*(h**3)*(1-0.63*(h/w)))
def resistance_circle (R, L, mu=0.001):
    return 8*mu*L/(np.pi*R**4)

def resistance_combination (list_resistances, mode):
    if mode == 'serial':
        return sum(list_resistances)
    if mode == 'parallel':
        inv_list = [1/i for i in list_resistances]
        # print(inv_list)
        return 1/sum(inv_list)

def number_of_particles(stream_width, dilution = 1/1125, channel_height = 0.08, frame_width=1.28):
    N_A = 6.022e23
    con_particles = 18.65e-9   #mul
    n_particles = con_particles*dilution *N_A * channel_height *stream_width*frame_width*10**(-9)
    print(n_particles)
    return n_particles

# number_of_particles(stream_width=1.1)


def merge_video(path_top, path_bottom, blockSize=9, C=-3, window_size=15, k = 0.008, frames = 50, method = '',
                map = False, map_source = False, channel_width = 2, px_to_mm = 1600,
                image_name_top='', image_name_bottom = ''):

    if channel_width < 2.56:
        px = int((2.56 - channel_width - 0.1)*px_to_mm/2)
    else:
        px = 0

    # Use list comprehension and zip to compare characters
    common_characters = [char1 for char1, char2 in zip(path_top, path_bottom) if char1 == char2]

    # Join the common elements back into a path string

    save_dir = ''.join(common_characters) + f'combined_{method}'
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    if map_source:
        path_top_0 = path_top.replace('Processed_Data', 'Data')
        path_top_0 = path_top_0[:path_top_0.index('_f')]
        path_bottom_0 = path_bottom.replace('Processed_Data', 'Data')
        path_bottom_0 = path_bottom_0[:path_bottom_0.index('_f')]
        prefix_top = get_prefix(path_top_0)
        prefix_bottom = get_prefix(path_bottom_0)

    for i in tqdm(range(11, frames)):
        top = cv2.imread(f'{path_top}\\{image_name_top}{str(i)}.tif', cv2.IMREAD_UNCHANGED)
        # top = top[0:2048-px]
        bottom = cv2.imread(f'{path_bottom}\\{image_name_bottom}{str(i)}.tif', cv2.IMREAD_UNCHANGED)
        # bottom = bottom[px:2048]

        combined = np.concatenate((top, bottom), axis=0)
        # combined = top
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

                top_source = cv2.imread(path_top_0 + '\\' + prefix_top + '_' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
                top_source = top_source[0:-px]
                bottom_source = cv2.imread(path_bottom_0 + '\\' + prefix_bottom + '_' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
                bottom_source = bottom_source[px:2048]
                combined_source = np.concatenate((top_source, bottom_source), axis=0)
                # combined_source = top_source
                combined_source = cv2.normalize(combined_source, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
                binary_image = cv2.cvtColor(combined_source, cv2.COLOR_GRAY2BGR)

                binary_image[mask != 0] = [200, 0, 0]

            else:
                binary_image = mask

        else:
            binary_image = combined
            # print('no thresholding applied')


        # Image.fromarray(binary_image.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')
        Image.fromarray(binary_image).save(str(save_dir) + '\\' + str(i) + '.tif')
        # cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', combined)


def D_coef_est (r):
    # r = atom radius
    return (scipy.constants.k*293.15) /(6*np.pi*1e-3*r)

# print(D_coef_est(135e-12))

print(((90e-6)**2)/1e-9)
# Source directory containing folders whose names you want to copy
# start_source = r"E:\Data\231127_YC"
# start_source = r'E:\Data\231204_YC'
# Destination directory where you want to copy the folder names
# end_source = r"E:\Data\231211_YC"
# copy_dir(start_source, end_source)

# h = 80*10**-6   # in m
# Q = 7.2*10**(-9)/60     # in m^3/s
# resistance_list = [resistance_rectangle(w=0.002,h=h, L = 0.03),resistance_rectangle(w=0.001,h=h, L = 0.03)]
# parallel_resistance = resistance_combination(resistance_list, mode='parallel')
# # print(resistance_list[0]/resistance_list[1])
#
# resistance_list_2 = [parallel_resistance, resistance_rectangle(w=0.002,h=h, L = 0.06), resistance_circle(L= 0.3, R=0.0005)]
# tot_resistance = resistance_combination(resistance_list_2, mode='serial')
# pressure = tot_resistance*Q
#
# resistance_list_s= [resistance_rectangle(w=0.002, h=h, L=0.02), resistance_rectangle(w=0.001, h=h, L = 0.015), resistance_rectangle(w=0.0015, h=h, L = 0.0005), resistance_circle(L= 0.1, R=0.0005)]
# # print(resistance_list_s)
# tot_resistance_s= resistance_combination(resistance_list_s, mode='serial')
# pressure_s = tot_resistance_s*Q
#
# print(f'pressure s in Pa:{pressure_s}, pressure in mbar:{pressure_s*0.01}')
# print(f'pressure y in Pa:{pressure}, pressure in mbar:{pressure*0.01}')



# source = r"E:\Processed_Data\231211_YC"
# source = r'F:\MA\\Processed_Data\\'
# # source = r'F:\MA\\Data\231121_YC'
# sub_dir = r"\Cube5\\"
# dates = ['231127_YC','231122_YC','231121_YC','231117_YC','231115_YC']
#
# for date in dates:
#     merge_video(f'{source}{date}{sub_dir}10x_AP_cube5_4to1125_SeraMP_Pole_M_4_0mms_t_f1to200_0',
#                 f'{source}{date}{sub_dir}10x_AP_cube5_4to1125_SeraMP_Pole_M_4_0mms_b_f1to200_0', frames=199, image_name_top='',
#                 image_name_bottom='', method='', blockSize=9, C=-3, map_source=False)