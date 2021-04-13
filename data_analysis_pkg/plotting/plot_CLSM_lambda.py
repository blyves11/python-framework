import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

import os
# from tqdm.notebook import tqdm

steps_number = 43
min_wavelength = 490
max_wavelength = 705
# path_5_8 = r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan1.png.frames/10x_6ph_12.4_firstscan_"
# path_7_5 = r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan3.png.frames/10x_6ph_12.4_scan3_"
# path_5_8 = r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan6.png.frames/10x_6ph_12.4_scan6_"

path = [r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan1.png.frames/10x_6ph_12.4_firstscan_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan2.png.frames/10x_6ph_12.4_scan2_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan3.png.frames/10x_6ph_12.4_scan3_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan4.png.frames/10x_6ph_12.4_scan4_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan5.png.frames/10x_6ph_12.4_scan5_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan6.png.frames/10x_6ph_12.4_scan6_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan7.png.frames/10x_6ph_12.4_scan7_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan8.png.frames/10x_6ph_12.4_scan8_",
        r"Z:\alex_yves\Experiments_confidential\Megan Hofmann\CLSM\IntroExample\10x_6ph_12.4_scan9.png.frames/10x_6ph_12.4_scan9_"]







top_left = [400,400]     # y,x notation for intensity
bottom_right = [500,500]

top_left_r = [0,0]     # y,x notation for referencing
bottom_right_r = [10,10]

intensities_list = []

# filename =  "L{:03d}.png".format(1)
# image = plt.imread(path_5_8 + filename)
# figure, ax = plt.subplots(1)
# rect = patches.Rectangle((top_left[1],top_left[0]),bottom_right[1]-top_left[1],bottom_right[0]-top_left[0], edgecolor='r', facecolor="none") # needs x,y
# rect_ref = patches.Rectangle((top_left_r[1],top_left_r[0]),bottom_right_r[1]-top_left_r[1],bottom_right_r[0]-top_left_r[0], edgecolor='b', facecolor="none") # needs x,y
# ax.imshow(image)
# ax.add_patch(rect)
# ax.add_patch(rect_ref)
# signal = np.mean(image[top_left[0]:bottom_right[0],top_left[1]:bottom_right[1]])
# reference = np.mean(image[top_left_r[0]:bottom_right_r[0],top_left_r[1]:bottom_right_r[1]])
#
# print("Signal:", signal, ", Reference:", reference)

x = np.linspace(min_wavelength,max_wavelength,steps_number)

plt.figure()

i = 0
for path in path:
    intensities = np.zeros(steps_number)

    i =i + 1
    for idx_f in range(0,steps_number):

        filename = path + "L{:03d}.png".format(idx_f+1)
        image = plt.imread(filename)
        intensities[idx_f] = np.mean(image[top_left[0]:bottom_right[0],top_left[1]:bottom_right[1]])


    plt.plot(x,intensities, label = i)


plt.legend()
plt.ylabel("intensity [a.u.]")
plt.xlabel("wavelength window")
plt.show()


#
# intensities_5_8 = np.zeros(steps_number)
# intensities_7_5 = np.zeros(steps_number)
#
# for idx_f in range(0,steps_number):
#     filename = path_5_8 + "L{:03d}.png".format(idx_f+1)
#     image = plt.imread(filename)
#     intensities_5_8[idx_f] = np.mean(image[top_left[0]:bottom_right[0],top_left[1]:bottom_right[1]])
#
# for idx_f in range(0,steps_number):
#     filename = path_7_5 + "L{:03d}.png".format(idx_f+1)
#     image = plt.imread(filename)
#     intensities_7_5[idx_f] = np.mean(image[top_left[0]:bottom_right[0],top_left[1]:bottom_right[1]])
#
#
# x = np.linspace(min_wavelength,max_wavelength,steps_number)
#
# plt.figure()
# plt.plot(x,intensities_5_8, color = 'b', label = "scan1")
# plt.plot(x,intensities_7_5, color = 'r', label = "scan3")
# plt.legend()
# plt.ylabel("intensity [a.u.]")
# plt.xlabel("wavelength window")
# plt.show()