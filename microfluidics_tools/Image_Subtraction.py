from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter
from tqdm import tqdm
import os
import cv2

main_path = r"E:\Data\231013_YC\\"
# folder = '10x_AP_cube12_1to44_SeraMP_Pole_M_2mms'
# path = r"E:\Data\231002_YC\Cube12P" + folder + '\\'
# save_path = r'E:\Processed_Data\\231002_YC\\Cube12P\\'
# prefix = 'image122'
start = 1
stop = 200

list_folder = [ 'Cube5']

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


def background_subtraction (path_background,  source_path ,path_save , dir , prefix_image, start_frame = start, frame_end = stop):
    save_dir = new_dir(path_save + dir)

    # width in pixel for gaussian filter (w - 1)/2 = int(truncate*std + 0.5)
    std = 2.5
    truncate = 4

    I1 = Image.open(path_background)
    back = np.array(I1).astype('int32')
    back = np.interp(back, (back.min(), back.max()), (0, 65535))
    back = gaussian_filter(back, sigma=std, mode='nearest', truncate=truncate)

    for i in tqdm(range (start_frame + 1, frame_end)):

        I_m = Image.open(source_path + prefix_image + '_' + str(i) + '.tif')
        main = np.array(I_m).astype('int32')
        main = np.interp(main, (main.min(), main.max()), (0, 65535))
        main = gaussian_filter(main, sigma=std, mode='nearest', truncate=truncate)


        # Calculate difference with saturation
        diff = np.clip(main - back, 0, 65535)
        diff = np.invert(diff.astype(np.uint16))
        # diff[diff > 1000] = 65535
        # diff = median_filter(diff, size=3)

        # Revert to PIL Image and save
        Image.fromarray(diff.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')


def dynamic_image_subtraction (source_path, path_save, dir, prefix_image,start_frame = start, frame_end = stop , px = 400):
    save_dir = new_dir(path_save + dir)

    # width in pixel for gaussian filter (w - 1)/2 = int(truncate*std + 0.5)
    std = 2.5
    truncate = 4

    if dir[-2:] == '_t':
        px_0 = 0
        px_e = -px

    elif dir[-2:] == '_b':
        px_0 = px
        px_e = 2048

    else:
        px_0 = 0
        px_e = 2048

    for i in tqdm(range (start_frame + 1, frame_end)):
        # open image as int32 for negative values and take the differences
        I1 = Image.open(source_path + prefix_image + '_' + str(i-1) + '.tif')
        back = np.array(I1).astype('int32')
        back = np.interp(back, (back.min(), back.max()), (0, 65535))
        back = gaussian_filter(back, sigma=std, mode='nearest', truncate=truncate)

        I_m = Image.open(source_path + prefix_image + '_' + str(i) + '.tif')
        main = np.array(I_m).astype('int32')
        main = np.interp(main, (main.min(), main.max()), (0, 65535))
        main = gaussian_filter(main, sigma=std, mode='nearest', truncate=truncate)


        # Calculate difference with saturation
        diff = np.clip(main - back, 0, 65535)
        diff = np.invert(diff.astype(np.uint16))
        diff = diff[px_0:px_e]

        # diff[diff > 10] = 65535
        # print(diff)
        # diff = median_filter(diff, size=3)

        # Revert to PIL Image and save
        cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', diff)


def parameter_investigation (source, prefix, frame, std_max , path_save, dir, truncate = 1, prio = False):
    std = 0
    save_dir = new_dir(path_save + dir)

    if prio:
        for i in tqdm(range (std, std_max+1)):
            I1 = Image.open(source + prefix + '_' + str(frame-1) + '.tif')
            back = np.array(I1).astype('int32')
            back = np.interp(back, (back.min(), back.max()), (0, 65535))
            back = gaussian_filter(back, sigma=i, mode='nearest', truncate=truncate)

            I_m = Image.open(source + prefix + '_' + str(frame) + '.tif')
            main = np.array(I_m).astype('int32')
            main = np.interp(main, (main.min(), main.max()), (0, 65535))
            main = gaussian_filter(main, sigma=i, mode='nearest', truncate=truncate)

            diff = np.clip(main - back, 0, 65535)
            diff = np.invert(diff.astype(np.uint16))

            Image.fromarray(diff.astype(np.uint16)).save(str(save_dir) + '\\' + str(frame) + '_prio='+str(prio) + '_std=' + str(i)+ '.tif')

    else:
        for i in tqdm(range(std, std_max+1)):
            I1 = Image.open(source + prefix + '_' + str(frame - 1) + '.tif')
            back = np.array(I1).astype('int32')
            back = np.interp(back, (back.min(), back.max()), (0, 65535))

            I_m = Image.open(source + prefix + '_' + str(frame) + '.tif')
            main = np.array(I_m).astype('int32')
            main = np.interp(main, (main.min(), main.max()), (0, 65535))

            diff = np.clip(main - back, 0, 65535)
            diff = np.invert(diff.astype(np.uint16))
            diff = gaussian_filter(diff, sigma=i, mode='nearest', truncate=truncate)


            Image.fromarray(diff.astype(np.uint16)).save(str(save_dir) + '\\' + str(frame) + '_prio='+str(prio) + '_std=' + str(i)+ '.tif')

def cv2_imgsub (source_path, path_save, dir, prefix_image,start_frame = start, frame_end = stop , px = 400):
    save_dir = new_dir(path_save + dir)

    if dir[-2:] == '_t':
        px_0 = 0
        px_e = -px

    elif dir[-2:] == '_b':
        px_0 = px
        px_e = 2048

    else:
        px_0 = 0
        px_e = 2048

    try:
        for i in tqdm(range (start_frame + 2, frame_end)):

            # open image as int32 for negative values and take the differences
            kernel_size = 5
            back = cv2.imread(source_path + prefix_image + '_' + str(i-2) + '.tif', cv2.IMREAD_UNCHANGED)
            # back = cv2.normalize(back, None, alpha=0, beta=65535, norm_type=cv2.NORM_MINMAX)
            back = cv2.GaussianBlur(back, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)
            main = cv2.imread(source_path + prefix_image + '_' + str(i) + '.tif', cv2.IMREAD_UNCHANGED)
            # main = cv2.normalize(main, None, alpha=0, beta=65535, norm_type=cv2.NORM_MINMAX)
            main = cv2.GaussianBlur(main, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)
            diff = cv2.subtract(main, back)
            # diff = cv2.GaussianBlur(diff, (kernel_size, kernel_size), cv2.BORDER_DEFAULT)


            # Calculate difference with saturation
            diff = diff[px_0:px_e]
            diff = cv2.bitwise_not(diff)


            # Revert to PIL Image and save
            Image.fromarray(diff.astype(np.uint16)).save(str(save_dir) + '\\' + str(i) + '.tif')
            # cv2.imwrite(str(save_dir) + '\\' + str(i) + '.tif', diff)

    except:
        print(dir)


# dynamic_image_subtraction()
# background_subtraction(r'E:\Data\230920_YC\Background\ex1.5.tif')
# parameter_investigation(path, prefix, 100, 10, prio= False)
# parameter_investigation(path, prefix, 100, 10, prio= True)
# parameter_investigation(path, prefix, 400, 1, prio= False)


for folders in list_folder:
    info = get_path_prefix(folders, main_path)
    check_folders(info[0])

    for j in range (len(info[2])):
        try:
            new_save_path = info[0][j].replace('Data', 'Processed_Data')
            # dynamic_image_subtraction(source_path=info[0][j], prefix_image=info[1][j], dir=info[2][j], path_save=new_save_path.replace(str(info[2][j]), ''))
            cv2_imgsub(source_path=info[0][j], prefix_image=info[1][j], dir=info[2][j],
                                      path_save=new_save_path.replace(str(info[2][j]), ''))
        except:
            print( info[3][j], 'did not work')

# info = get_path_prefix(list_folder[0], main_path)
# new_save_path = info[0][0].replace('Data', 'Processed_Data')
# cv2_imgsub(source_path=info[0][0], prefix_image=info[1][0], dir=info[2][0], path_save=new_save_path.replace(str(info[2][0]), ''))