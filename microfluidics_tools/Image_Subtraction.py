from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter, median_filter
from tqdm import tqdm
import os

folder = '10x_snail_1to2785_SeraMP_ITO_d1_50mm_Top_M4'
path = r"E:\Data\230628_YC\\" + folder + '\\'
save_path = r'E:\Processed_Data\\'
# path_3 = r'C:\Users\cao1l\OneDrive - ETH Zurich\4x18mul_min_ry_2\\'
prefix = 'Image18'
start = 600
stop = 651

# width in pixel for gaussian filter (w - 1)/2 = int(truncate*std + 0.5)
std = 2
truncate = 0.5


def new_dir(path):
    i = 0
    while os.path.exists(path + '_f' + str(start) + 'to' + str(stop) + '_edited_' + str(i)):
        i += 1
    new_folder_name = path + '_f' + str(start) + 'to' + str(stop) + '_edited_' + str(i)
    os.makedirs(new_folder_name)
    return new_folder_name


I1 = Image.open(path + prefix + '_' + str(start) + '.tif')
# I1 = Image.open(path + 'Test_Flow_Concentration-' + str(start + 10000) + '.tif')
back = np.array(I1).astype('int32')
# normalize all values to be between 0 and 1
# back = (back-np.min(back))/(np.max(back)-np.min(back))
# back = np.divide(back, 65535)
# print(back)
# back = gaussian_filter(back, sigma=std, mode='nearest', truncate=truncate)
save_dir = new_dir(save_path + folder)
for i in tqdm(range (start, stop)):
    I_m = Image.open(path + prefix + '_' + str(i) + '.tif')
    # I_m = Image.open(path + 'Test_Flow_Concentration-' + str(i +10000) + '.tif')
    main = np.array(I_m).astype('int32')
    # main = (main - np.min(main)) / (np.max(main) - np.min(main))
    # main = np.divide(main, 65535)
    # main = gaussian_filter(main, sigma=std, mode='nearest', truncate=truncate)

    # Calculate difference with saturation
    diff = np.clip(main - back, 0, main.max())
    diff = gaussian_filter(diff, sigma=std, mode='nearest', truncate=truncate)
    # print(diff)
    # diff = np.multiply(diff, 65535)
    # print(diff)

    # diff = median_filter(diff, size=3)

    # Revert to PIL Image and save
    Image.fromarray(diff.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')

