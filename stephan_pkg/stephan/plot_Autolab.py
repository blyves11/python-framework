from auxilliaries.plotting_library import standard_figure_settings
from data_analysis.plot_cv_data import plot_multiple_curves_region, plot_multiple_curves, plot_all_curves_cycle, \
    plot_curve
import numpy as np

standard_figure_settings()

directory = 'Z:/Experiments/Stephan_Leuch/SL_14_linearityOfConcentration/'
names = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10',
         '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
         '21', '22', '23', '24', '25', '27', '28', '29', '30',
         '31', '33', '34', '35', '36']
# names = map(str,list)

dir_list = []
fname_list = []
for name in names:
    directory_exact = directory + 'SL14_Test_' + name + '\\'
    fname = 'SL14_Test_' + name + '(3).txt'
    plot_curve(directory_exact, fname, pot_region=[-1, 1.2])

#

"""comparison"""
# directory = 'Z:/Experiments/Stephan_Leuch/SL14_linearityOfConcentration/'
# names = np.arange(6, 8)
# label = names.astype(str)
#
# dir_list = []
# fname_list = []
# for name in names:
#     dir = directory + 'SL14_Test_' + str(name) + '\\'
#     dir_list.append(dir)
#     fname_list.append('SL14_Test_' + str(name) + '(3).txt')
#
# # # #
# #
# print(len(dir_list))
# plot_multiple_curves_region(dir_list, fname_list, label=label, pot_region=[0, 1.2])  # ,'7','8'])
