
import numpy as np
import matplotlib.pylab as plt
from data_analysis.autolab2 import Autolab_Measurement
from auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines


# standard_figure_settings_no_lines(figsize_y=10,figsize_x=10,markersize=1)
directory = r'Z:\alex_yves\Experiments_confidential\Vlastimil Jirasko\VJ_184-EC220629  -Prescan 3rd gen\\'

folders = range(1,30)
color= ['C1','C1','C1','C2','C2','C1','C1','C2','C2','C2','C2','C2','C2','C2','C2','C2',
        'C1','C1','C1','C2','C1','C2','C2','C1','C2','C1','C1','C2','C1','C1']

# color2 = [
#             'C1', 'C1', 'C2','C2','C2','C1', 'C1','C1', 'C1',
#           'C2','C2','C2','C2','C2','C1','C2','C1','C1','C2',
#           'C2','C1','C2','C1', 'C1','C1', 'C1','C1','C2','C2'
# ]

#prescan
# for i in range(len(folders)):
#     meas = np.loadtxt(directory +  str(folders[i]) + '\\'  + 'CSV.txt',skiprows=1)
#     ref = np.loadtxt(directory + str(folders[i])  + '\\' + 'REF.txt',skiprows=1)
#
#
#     prescan_meas = meas[meas[:,3]<2,:]
#     time_prescan_meas = prescan_meas[:,0]
#     voltage_prescan_meas = prescan_meas[:,1]
#     current_prescan_meas = prescan_meas[:,2]
#
#     prescan_ref = ref[ref[:,3]<2,:]
#     time_prescan_ref = prescan_ref[:,0]
#     voltage_prescan_ref = prescan_ref[:,1]
#     current_prescan_ref = prescan_ref[:,2]
#
#     plt.plot(voltage_prescan_meas , current_prescan_meas, color = color[i], marker = ".", linestyle='')
#     #plt.plot(voltage_prescan_ref, current_prescan_ref, color = 'C0')
#     #plt.plot(voltage_prescan_ref, current_prescan_ref, color = color2[i],marker = '.',linestyle = '')#label = folders[i], marker = ".",linestyle='')#,
# plt.xlim([-10,50])
# plt.ylim(-150000,150000)
# plt.legend()
# plt.show()

#postscan
# for i in range(len(folders)):
#     meas = np.loadtxt(directory +  str(folders[i]) + '\\'  + 'CSV.txt',skiprows=1)
#     ref = np.loadtxt(directory + str(folders[i])  + '\\' + 'REF.txt',skiprows=1)
#
#
#     measurement = meas[meas[:,3]==4,:]
#     time_measurement = measurement[:,0]
#     voltage_measurement = measurement[:,1]
#     current_measurement = measurement[:,2]
#
#     reference = ref[ref[:,3]==4,:]
#     time_reference = reference[:,0]
#     voltage_reference = reference[:,1]
#     current_reference = reference[:,2]
#
#     plt.plot(voltage_measurement , current_measurement, color = color[i])
#     plt.plot(voltage_reference , current_reference, color = 'C0')
#
# plt.show()

# measurment
# for i in range(len(folders)):
#     meas = np.loadtxt(directory +  str(folders[i]) + '\\'  + 'CSV.txt',skiprows=1)
#     ref = np.loadtxt(directory + str(folders[i])  + '\\' + 'REF.txt',skiprows=1)
#
#
#     measurement = meas[meas[:,3]==4,:]
#     time_measurement = measurement[:,0]
#     voltage_measurement = measurement[:,1]
#     current_measurement = measurement[:,2]
#
#     reference = ref[ref[:,3]==4,:]
#     time_reference = reference[:,0]
#     voltage_reference = reference[:,1]
#     current_reference = reference[:,2]
#
#     # plt.plot(voltage_measurement , current_measurement, color = color[i])
#     # plt.plot(voltage_reference , current_reference, color = 'C0')
#     #plt.plot(voltage_reference , current_reference, color = color2[i])
#
# plt.xlim([0,400])
# plt.ylim([0,4000])
# plt.show()


#measurment normalized to postscan
# for i in range(len(folders)):
#     meas = np.loadtxt(directory +  str(folders[i]) + '\\'  + 'CSV.txt',skiprows=1)
#     ref = np.loadtxt(directory + str(folders[i])  + '\\' + 'REF.txt',skiprows=1)
#
#
#     measurement = meas[meas[:,3]==4,:]
#     time_measurement = measurement[:,0]
#     voltage_measurement = measurement[:,1]
#     current_measurement = measurement[:,2]/max(measurement[:,2])
#
#     reference = ref[ref[:,3]==4,:]
#     time_reference = reference[:,0]
#     voltage_reference = reference[:,1]
#     current_reference = reference[:,2]/max(reference[:,2])
#
#     plt.plot(voltage_measurement , current_measurement, color = color[i])
#     plt.plot(voltage_reference , current_reference, color = 'C0')
#
# plt.xlim([0,400])
# plt.ylim([0,5*10**(-8)])
# plt.show()


#calculate CV
max_sig = []
max_ref = []
for i in range(len(folders)):
    # if color[i] == 'C1':
    #     continue
    meas = np.loadtxt(directory +  str(folders[i]) + '\\'  + 'CSV.txt',skiprows=1)
    ref = np.loadtxt(directory + str(folders[i])  + '\\' + 'REF.txt',skiprows=1)


    measurement = meas[meas[:,3]==4,:]
    time_measurement = measurement[:,0]
    voltage_measurement = measurement[:,1]
    current_measurement = measurement[:,2]

    reference = ref[ref[:,3]==4,:]
    time_reference = reference[:,0]
    voltage_reference = reference[:,1]
    current_reference = reference[:,2]

    max_sig.append(np.max(current_measurement[1250:1550]))
    max_ref.append(np.max(current_reference[1250:1550]))

max_sig = np.asarray(max_sig)
max_ref = np.asarray(max_ref)

print("max_sig", max_sig)
print("mean_sig", np.mean(max_sig))
print("std_sig", np.std(max_sig))
print("cv_sig", np.std(max_sig)/np.mean(max_sig))


print("max_ref", max_ref )
print("mean_ref", np.mean(max_ref ))
print("std_ref", np.std(max_ref))
print("cv_ref", np.std(max_ref)/np.mean(max_ref))
#
# plt.xlim([0,400])
# plt.ylim([0,5*10**(-8)])
# plt.show()