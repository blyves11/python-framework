import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter
from tqdm import tqdm
import os
import cv2
from skimage.filters import difference_of_gaussians


main_path = r"E:\Data\231211_YC\\"
# main_path = r'C:\work\MA\Data\231117_YC\\'
channel_width = 2
# folder = '10x_AP_cube12_1to44_SeraMP_Pole_M_2mms'
# path = r"E:\Data\231002_YC\Cube12P" + folder + '\\'
# save_path = r'E:\Processed_Data\\231002_YC\\Cube12P\\'
# prefix = 'image122'
start = 1
stop = 2000
# ['noMag',  'Cube12P', 'Noise', 'Distance', 'Cube12P_Speed', 'Cube12PerpP', 'Cube12Axis', 'Cube5', 'Cuboid10',
# 'Cuboid30', 'Cuboid10_Speed', 'Distance_Speed', 'noMag_Speed']
# ['Noise', 'Distance_Speed', 'noMag_Speed_10mm', 'noMag_Speed_20mm', 'noMag_Speed_30mm', 'noMag_Speed_50mm', 'noMag_Speed_1to1125', 'noMag_Speed_2to1125', 'noMag_Speed_10to1125']
list_folder = [ 'Distance_Speed', 'noMag_Speed_10mm', 'noMag_Speed_20mm', 'noMag_Speed_30mm', 'noMag_Speed_50mm', 'noMag_Speed_1to1125', 'noMag_Speed_2to1125', 'noMag_Speed_10to1125']


def get_path_prefix (directory, path):
    alldirlist = [ item for item in os.listdir(path + directory + '\\')]

    list_prefix = []
    list_path = []
    for i in range (len(alldirlist)):
        try:
            list_path.append(path + directory + '\\' + alldirlist[i] + '\\')
            file_name = os.listdir(list_path[i])[0]
            # print(file_name)
            if '_' in file_name:
                list_prefix.append(file_name[:file_name.index('_')])
        except:
            pass


    return list_path, list_prefix, alldirlist

def check_folders(list_path):
    for paths in list_path:
        if len(os.listdir(paths)) == 0:
            print(paths, 'there is an empty folder')
            exit()


def new_dir(path):
    i = 0
    while os.path.exists(path + '_f' + str(start) + 'to' + str(stop) + '_' + str(i)):
        i += 1
    new_folder_name = path + '_f' + str(start) + 'to' + str(stop) + '_' + str(i)
    os.makedirs(new_folder_name)
    return new_folder_name


# Check if CUDA (GPU) support is available
def check_cuda ():
    cv2.cuda.setDevice(0)
    cuda_device_count = cv2.cuda.getCudaEnabledDeviceCount()

    if cuda_device_count > 0:
        print(f"CUDA is available. Found {cuda_device_count} CUDA-enabled device(s).")
        return True
    else:
        print("CUDA is not available on this system. Proceed with processing via CPU")
        return False

def simple_subtraction (source_path, path_save, dir, prefix_image,start_frame = start, frame_end = stop):
    save_dir = new_dir(path_save + dir)

    try:
        for i in tqdm(range(start_frame + 10, frame_end)):
            # open image as int32 for negative values and take the differences
            kernel_size = 5
            # back = cv2.imread(source_path + prefix_image + '_' + f"{i:04}" + '.tif', cv2.IMREAD_UNCHANGED)
            back = cv2.imread(source_path + prefix_image + '_' + f"{i}" + '.tif', cv2.IMREAD_UNCHANGED)
            back = cv2.GaussianBlur(back, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)
            # main = cv2.imread(source_path + prefix_image + '_' + f"{i-10:04}" + '.tif', cv2.IMREAD_UNCHANGED)
            main = cv2.imread(source_path + prefix_image + '_' + f"{i-10}" + '.tif', cv2.IMREAD_UNCHANGED)
            main = cv2.GaussianBlur(main, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)

            diff = cv2.subtract(main, back)

            # Revert to PIL Image and save
            Image.fromarray(diff).save(str(save_dir) + '\\' + str(i) + '.tif')
            # cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', diff)

    except:
        print(dir)

simple_subtraction(r'D:\_Microfluidics\_Magnetic_Separation\Zeiss_Hamatsu_Orca\230403_YC\4x_13_6mul_min_ry_uin_2\\', r'F:\MA\Processed_Data\\', '4x_13_6mul_min_ry_uin_2', 'Image30')

def cv2_imgsub (source_path, path_save, dir, prefix_image,start_frame = start, frame_end = stop , channel_width = 2, px_to_mm = 1600):
    save_dir = new_dir(path_save + dir)

    if channel_width < 2.56:
        px = int((2.56 - channel_width - 0.1)*px_to_mm/2)
    else:
        px = 0

    if dir[-2:] == '_t':
        px_0 = 0
        if px != 0:
            px_e = -px
        else:
            px_e = 2048

    elif dir[-2:] == '_b':
        px_0 = px
        px_e = 2048

    else:
        px_0 = 0
        px_e = 2048

    try:
        for i in tqdm(range (start_frame + 10, frame_end)):

            # open image as int32 for negative values and take the differences
            kernel_size = 5
            # back = cv2.imread(source_path + prefix_image + '_' + str(i-2) + '.tif', cv2.IMREAD_UNCHANGED)
            back = cv2.imread(source_path + prefix_image + '_' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
            back = back[px_0:px_e]
            # back = cv2.normalize(back, None, 0, 65535, cv2.NORM_MINMAX, cv2.CV_16U)
            back = cv2.GaussianBlur(back, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)
            # back = bandpass(back)
            # back = gaussian_filter(back, sigma=1,mode='nearest')
            main = cv2.imread(source_path + prefix_image + '_' + str(i-10) + '.tif', cv2.IMREAD_UNCHANGED)
            main = main[px_0:px_e]
            # main = gaussian_filter(main, sigma=1.6, mode='nearest')
            # main = cv2.normalize(main, None, 0, 65535, cv2.NORM_MINMAX, cv2.CV_16U)
            main = cv2.GaussianBlur(main, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)
            # main = bandpass(main)

            diff = cv2.subtract(main, back)

            #
            # back2 = cv2.imread(source_path + prefix_image + '_' + str(i-1) + '.tif', cv2.IMREAD_UNCHANGED)
            # back2 = back2[px_0:px_e]
            #
            # back2 = gaussian_filter(back2, sigma=1,mode='nearest')
            # main2 = cv2.imread(source_path + prefix_image + '_' + str(i-1) + '.tif', cv2.IMREAD_UNCHANGED)
            # main2 = main2[px_0:px_e]
            # main2 = gaussian_filter(main2, sigma=1.6, mode='nearest')
            #
            # diff2 = cv2.subtract(main2, back2)
            #
            # diff = cv2.subtract(diff2,diff)
            # diff = cv2.GaussianBlur(diff, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)


            # diff = difference_of_gaussians(diff, 1)

            # im1 = gaussian_filter(diff, sigma=1,mode='nearest')
            # #
            # im2 = gaussian_filter(diff, sigma=1.6, mode='nearest')
            # #
            # diff = cv2.subtract(im1,im2)


            # Calculate difference with saturation
            # diff = diff[px_0:px_e]
            # print(px_0, px_e)
            # diff = cv2.bitwise_not(diff)


            # Revert to PIL Image and save
            Image.fromarray(diff).save(str(save_dir) + '\\' + str(i) + '.tif')
            # cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', diff)

    except:
        print(dir)




for folders in list_folder:
    info = get_path_prefix(folders, main_path)
    check_folders(info[0])
print('there are no empty folders, proceed with subtraction')


# for folders in list_folder:
#     info = get_path_prefix(folders, main_path)
#     for j in range (len(info[2])):
#         try:
#             new_save_path = info[0][j].replace('Data', 'Processed_Data')
#             # new_save_path = new_save_path.replace('C:\work\MA\\','E:\\')
#             cv2_imgsub(source_path=info[0][j], prefix_image=info[1][j], dir=info[2][j],
#                                       path_save=new_save_path.replace(str(info[2][j]), ''), channel_width= channel_width)
#         except:
#             print( info[3][j], 'did not work')

# check_cuda()


