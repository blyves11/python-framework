from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter, median_filter
from tqdm import tqdm
import os

folder = '4x_3_6mul_min_ry_uin'
path = r"D:\Data\230403_YC\\" + folder + '\\'
save_path = r'C:\work\Master_Thesis\Scripts\result\\'
# path_3 = r'C:\Users\cao1l\OneDrive - ETH Zurich\4x18mul_min_ry_2\\'
prefix = 'Image28'
start = 220
stop = 1001


def new_dir(path):
    i = 0
    while os.path.exists(path + '_edited_' + str(i)):
        i += 1
    new_folder_name = path + '_edited_' + str(i)
    os.makedirs(new_folder_name)
    return new_folder_name


I1 = Image.open(path + prefix + '_1.tif')
back = np.array(I1).astype('int32')
save_dir = new_dir(save_path + folder)
for i in tqdm(range (start, stop)):
    I_m = Image.open(path + prefix + '_' + str(i) + '.tif')
    main = np.array(I_m).astype('int32')

    # Calculate difference with saturation
    diff = np.clip(main - back, 0, main.max())
    diff = gaussian_filter(diff, sigma=0.6)
    # diff = median_filter(diff, size=3)

    # Revert to PIL Image and save
    Image.fromarray(diff.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')

