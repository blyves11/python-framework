from sven_pkg.sven.sven_figure_settings import sven_figure_settings
from data_analysis.plot_cv_data import plot_multiple_curves_region, plot_multiple_curves, plot_all_curves_cycle,plot_curve
import numpy as np



sven_figure_settings()

#directory = 'Z:\\alex_yves\Experiments\Sven Thumann\ST005\\'
#names = ['1','2','3']
# names = map(str,list)

#dir_list = []
#fname_list = []
#for name in names:

    #directory_exact = directory + 'Strip ' + name +'- 0.3 OD Gold'
    #fname = 'Strip ' + name + '(3).txt'
    #plot_curve(directory_exact,fname,pot_region=[-1,1.2], savename = 'entirer pot span')


"""comparison"""
directory = 'Z:\\alex_yves\Experiments\Sven Thumann\ST006\\'
names = ['6','7', '8']
subnames = ['1', '2', '3']
label = ['6.1','6.2', '6.3', '7.1', '7.2', '7.3', '8.1', '8.2', '9.1']
# names = map(str,list)

dir_list = []
fname_list = []
for name in names:
    for subname in subnames:

        dir = directory + 'Run ' + name +'\\'

        dir_list.append(dir)
        fname_list.append('Run ' + str(name) + '.' + str(subname) + '(3).txt')



plot_multiple_curves_region(dir_list, fname_list,label = label, pot_region=[0,0.6]) #,'7','8'])


# directory = 'Z:\\alex_yves\Experiments\Sven Thumann\ST005\\'
# # names= np.arange(3,6)
# # label = names.astype(str)
# names = [5,3,4,6]
# label = ['5','3','4','6']
#
#
#
# dir_list = []
# fname_list = []
# for name in names:
#     dir = directory + 'Strip ' + str(name) + '\\'
#     dir_list.append(dir)
#     fname_list.append('Strip ' + str(name)+'(3).txt')
#
# # # #
# #
# print(len(dir_list))
