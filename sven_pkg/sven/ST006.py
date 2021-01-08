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
directory = 'X:\\alex_yves\Experiments\Sven Thumann\ST009'
names = ['16','17','18']
#subnames = ['1', '2', '3']
label = ['4','5','6']
# names = map(str,list)

dir_list = []
fname_list = []
for name in names:
    #for subname in subnames:

        dir = directory +'\\'

        dir_list.append(dir)
        fname_list.append(str(name) + '(1).txt')

plot_multiple_curves_region(dir_list, fname_list, label = label, pot_region=[0,1]) #,'7','8'])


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
