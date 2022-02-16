import numpy as np
import matplotlib.pylab as plt
from data_analysis.autolab2 import Autolab_Measurement
from auxilliaries.plotting_library import standard_figure_settings, standard_figure_settings_no_lines

standard_figure_settings_no_lines(figsize_y=10,figsize_x=10,markersize=1)
directory = r'Z:\alex_yves\Experiments_confidential\Vlastimil Jirasko\VJ_149-220216 - FS-solubleAu-buffer\\'
savedata = r'Z:\alex_yves\Experiments_confidential\Vlastimil Jirasko\VJ_149-220216 - FS-solubleAu-buffer\\'

folders = [
    1,2,7,
    3,4,
    8,9,
    11,

]

l_list = [

    '3/4-HKA50_1','3/4-HKA50_2','3/4-HKA50_7',
    'FS-H/HKA50_3','FS-H/HKA50_4',
    'FS-HA50/HKA50_8','FS-HA50/HKA50_9',
    'FS-HKA50/HKA50_11',

]

c_list = [

    'C0','C0','C0',
    'C7','C7',
    'C3','C3',
    'C2','C2',

    # 'C1','C2','C4','C3','C7','C8','C9',
]


am = Autolab_Measurement()
am_raw = Autolab_Measurement()

for folder in folders:
    print(folder)
    filename = directory + str(folder) + '\\'


    # def moving_average(a, n) :
    #     ret = np.cumsum(a, dtype=float)
    #     ret[n:] = ret[n:] - ret[:-n]
    #     return ret[n - 1:] / n
    #     data_meas = np.loadtxt('ANALYSIS.txt', delimiter = '\t',skiprows = 1, usecols = (5,6))
    data = np.loadtxt(filename + 'ANALYSIS.txt', delimiter = '\t', skiprows = 1,usecols = (6,7,12,13))



    data2 = np.loadtxt(filename + 'CSV.txt', delimiter = '\t', skiprows = 1)

    pot_meas_raw = data2[data2[:,3]==3,1]/1000
    cur_pla_raw = data2[data2[:,3]==3,2]


    current_meas = data[:,1]
    potential_meas = data[:,0]/1000

    current_ref = data[:,3]
    potential_ref = data[:,2]/1000



    # current_meas = moving_average(current_meas,50)
    # potential_meas = moving_average(potential_meas,50)


    index = 0

    all_data = {'directory':                    savedata,
                'label':                        str(folder),
                'measurment_fname':             "measurement",
                'measurement_up_current':       current_meas,
                'measurement_up_potential':     potential_meas}

    am.dataFrame = am.dataFrame.append(all_data, ignore_index=True)

    all_data_raw = {'directory':                    savedata,
                    'label':                        str(folder),
                    'measurment_fname':             "measurement",
                    'measurement_up_current':       cur_pla_raw,
                    'measurement_up_potential':     pot_meas_raw}

    am_raw.dataFrame = am_raw.dataFrame.append(all_data_raw, ignore_index=True)






    # current_ref = moving_average(current_ref,50)
    # potential_ref = moving_average(potential_ref,50)
    #plt.plot(potential_ref,current_ref, label = 'ref')


    all_data2 = {'directory':                             savedata,
                 'label':                                  str(folder),
                 'reference_measurment_fname':             str(folder),
                 'reference_measurement_up_current':       current_ref,
                 'reference_measurement_up_potential':     potential_ref}

    index = am.dataFrame[am.dataFrame['label'] == str(folder)].index


    for key in all_data2:
        # if key == 'label' or 'directory':
        #     continue
        # else:
        am.dataFrame[key][index[0]] = all_data2[key]




# am_raw.plot_all_measurements(pot_region=[-1.2,0.45], save_name='raw_data',
# #                              x = 'measurement_up_potential',
# #                              y = 'measurement_up_current')

am.normalize('measurement_up_current')
am.normalize('reference_measurement_up_current')




am.plot_all_measurements(pot_region=[-1.2,0.3],save_name='title_')
#am.plot_all_measurements(x = 'reference_measurement_up_potential', y ='reference_measurement_up_current',pot_region=[-1.2,0.3],save_name='_ref')


am.substract_reference()
am.substract_reference(normalized = 'normalized_')



# am.plot_multiple_measurements(pot_region=[-0.4 ,0.3], save_name='measurement',
#                               x = 'measurement_up_potential',
#                               y = 'normalized_measurement_up_current', legend = True, color_list=c_list, label_list=l_list)
#
# am.plot_multiple_measurements(pot_region=[-1.2,0.45], save_name='not norm measurement',
#                               x = 'measurement_up_potential',
#                               y = 'measurement_up_current', legend = True,color_list=c_list, label_list=l_list)
#
# am.plot_multiple_measurements(pot_region=[-0.0,0.45], save_name='not norm measurement zoom',
#                               x = 'measurement_up_potential',
#                               y = 'measurement_up_current', legend = True,color_list=c_list, label_list=l_list)
#
# am.plot_multiple_measurements(pot_region=[-0.4 ,0.3], save_name='reference',
#                               x = 'reference_measurement_up_potential',
#                               y = 'normalized_reference_measurement_up_current', legend = True,
#                               color_list=c_list, label_list=l_list)
#
# am.plot_multiple_measurements(pot_region=[-1.2 ,0.45], save_name='not norm reference',
#                               x = 'reference_measurement_up_potential',
#                               y = 'reference_measurement_up_current',
#                               legend = True, color_list=c_list, label_list=l_list)
#
#
# am.plot_multiple_measurements(pot_region=[0.0 ,0.45], save_name='not norm reference zoom',
#                               x = 'reference_measurement_up_potential',
#                               y = 'reference_measurement_up_current',
#                               legend = True, color_list=c_list, label_list=l_list)


#am.plot_multiple_measurements(pot_region=[-1.2 ,0.5], save_name='_measurement substracted',
#                              x = 'normalized_substracted_reference_potential',
#                              y = 'normalized_substracted_reference_current',
#                               legend = True, color_list=c_list, label_list=l_list)
#
#
#am.plot_multiple_measurements(pot_region=[-1.2 ,0.5], save_name='not norm measurement substracted',
#                              x = 'substracted_reference_potential',
#                              y = 'substracted_reference_current',
#                               legend = True, color_list=c_list, label_list=l_list)

neg_signal = []
neg_signal_device = []
max = am.find_max(cutoff = 0.3) * 10**-9
print('test line max: ', max)
print('test line mean: ', np.mean(max))
print('test line std: ', np.std(max))
print('test line cv: ', np.std(max)/ np.mean(max))




neg_signal = []
neg_signal_device = []
max_ref = am.find_max(cutoff = 0.3, x = 'reference_measurement_up_potential' , y = 'reference_measurement_up_current') * 10**-9
print('ref max: ', max_ref)
print('ref mean: ', np.mean(max_ref))
print('ref std: ', np.std(max_ref))
print('ref cv: ', np.std(max_ref)/ np.mean(max_ref))

ratio = max/max_ref
print('ratio T/R: ', ratio)
print('ratio T/R mean: ', np.mean(ratio))
print('ratio T/R std: ', np.std(ratio))
print('ratio T/R cv: ', np.std(ratio)/ np.mean(ratio))


neg_integation_signal = am.integrated_signal( -0.15,0, x = 'measurement_up_potential', y = 'normalized_measurement_up_current')
print('test line negative integration: ', neg_integation_signal)
print('test line negative integration mean: ', np.mean(neg_integation_signal))
print('test line negative integration std: ', np.std(neg_integation_signal))
print('test line negative integration cv: ', np.std(neg_integation_signal)/ np.mean(neg_integation_signal))

neg_integation_ref = am.integrated_signal( -0.15,0,x = 'reference_measurement_up_potential', y = 'normalized_reference_measurement_up_current')
print('ref negative integration: ', neg_integation_ref)
print('ref negative integration mean: ', np.mean(neg_integation_ref))
print('ref negative integration std: ', np.std(neg_integation_ref))
print('ref negative integration cv: ', np.std(neg_integation_ref)/ np.mean(neg_integation_ref))

pos_integation_signal = am.integrated_signal(0,0.4, x = 'measurement_up_potential', y = 'measurement_up_current')
print('test line positive integration: ', pos_integation_signal )
print('test line positive integration mean: ', np.mean(pos_integation_signal ))
print('test line positive integration std: ', np.std(pos_integation_signal ))
print('test line positive integration cv: ', np.std(pos_integation_signal )/ np.mean(pos_integation_signal ))



pos_integation_ref = am.integrated_signal(0,0.4, x = 'reference_measurement_up_potential',y = 'reference_measurement_up_current')
print('ref positive integration: ', pos_integation_ref )
print('ref positive integration mean: ', np.mean(pos_integation_ref  ))
print('ref positive integration std: ', np.std(pos_integation_ref ))
print('ref positive integration cv: ', np.std(pos_integation_ref )/ np.mean(pos_integation_ref ))




# for i in range(len(folders)):
#     current = am.dataFrame['normalized_substracted_reference_current'].values[i]
#     volta =  am.dataFrame['normalized_substracted_reference_potential'].values[i]
#
#     current = current[volta>-0.5]
#     volta = volta[volta>-0.5]
#
#     current= current[volta<0.1]
#     volta = volta[volta<0.1]
#
#     neg_signal.append(np.sum(current[current>0])*100)
#     filename = directory + str(i+2) + '\\'
#     neg_signal_device.append(np.loadtxt(filename + 'ANALYSIS.txt', delimiter = '\t', skiprows = 1, max_rows = 1)[0])
print(neg_signal)
print(neg_signal_device[:])
# am.plot_multiple_measurements_normalized_to_plating(pot_region=[-0.3,0.5], save_name='meas', color_list=c_list, label_list=l_list)
# am.plot_multiple_measurements_normalized_to_plating(pot_region=[-0.3,0.5],
#                                                     x = 'reference_measurement_up_potential',
#                                                     y= 'reference_measurement_up_current',
#                                                     save_name='ref', color_list=c_list, label_list=l_list)


#color_list=c_list, label_list=l_list)


#plt.show()