import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import seaborn as sns

path = r'Z:\alex_yves\Experiments\Sven Thumann\ST004 Second Optical Signal\Profile Plots reviewed/'

colormap = ['red', 'blue', 'green', 'yellow']

run_40 = 0
fig1, axs = plt.subplots(2, 2, figsize=(3.34,3.34))
for f, file in enumerate(os.listdir(path)):
     if file.startswith('100'):
        plt.figure(figsize=(3.34, 3.34))
        df2 = pd.read_csv(path + file, delimiter=';')
        print(df2)
        plt.xlabel('Absorption Time (min)')
        plt.ylabel('Pixel Intensity')
        plt.xticks([7,9,11,13,15])
        plt.yticks([130,135,140,145])
        plt.scatter(df2.iloc[:, 2], df2.iloc[:, 3])
        #plt.title('Test Line Intensities of 100nm GNP Strips')
        #fig = plt.figure(figsize=(9, 12))
        #fig.suptitle('Test Line Intensities of 40nm GNP Strips', fontsize=16)

     if file.startswith('40'):
        run_40 += 1
        for s in range(1,5):
            df = pd.read_excel(path+file, sheet_name='Strip{}'.format(s))

            print('dataframe for plots:')
            print(df)
            ax = axs[(s-1)//2,(s-1)%2]
            ax.plot(df.iloc[:, 0], df.iloc[:, 2], color=colormap[run_40 - 1], label='Run_{}'.format(f))
            #ax.legend(loc='lower right')
            ax.set_xticks([10,30,50,70])
            ax.set_yticks([140,160,180,200,220])
            ax.set_xlabel('Distance (pixels)', fontsize = 10)
            ax.set_ylabel('Pixel Intensity', fontsize = 10)
        handles, labels = ax.get_legend_handles_labels()
        fig1.legend(handles, labels, loc='center right')


plt.show()

exit()