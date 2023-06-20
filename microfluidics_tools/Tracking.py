import numpy as np
from matplotlib import pyplot as plt
import pims
import os
import trackpy as tp
import pandas as pd
from datetime import datetime
import time
import auxilliaries.plotting_library as pl

start = time.time()
path = r"C:\work\Master_Thesis\Scripts\result\4x90mm_Cube_1to2785_SeraMP_d1_10mm_reduced_crop\\"
# path_tracking_data = r"C:\work\Master_Thesis\Scripts\result\tracking_data_07_06_2023_18_56_Particle_assembly_test_ps7_minmass220000_max_dis30_mem150.csv"
path_tracking_data = r'E:\Tracking_Data\tracking_data_19_06_2023_17_40_Channel_speed_test_ps15_minmass1000000_max_dis25_mem3.csv'
save_path = r'C:\work\Master_Thesis\Scripts\result'
add_info = 'Particle_assembly_test'
frames = pims.open(path + '*.tif')
pixel_size = 11
minmass = 400000
max_travel = 30
memory = 150

mframe = 10
test_frame = 130
tp.quiet()


def adjust_tracking (test_frame, ps, m_mass = None):

    f = tp.locate(frames[test_frame], ps, invert=True, minmass= m_mass)
    tp.annotate(f, frames[test_frame])
    #
    print(len(f))

    fig, ax = plt.subplots()
    ax.hist(f['mass'], bins=20)

    # Optionally, label the axes.
    ax.set(xlabel='mass', ylabel='count')

    plt.show()


def track_particles(ps, m_mass, max_distance, mem, min_points):

    f = tp.batch(frames[1:], ps, minmass=m_mass, invert=True, processes=1)
    t = tp.link(f, max_distance, memory=mem)

    dt_string = datetime.now().strftime("%d_%m_%Y_%H_%M")
    f.to_csv(save_path + '\\recognition_data_' + dt_string + '_' + add_info + '.csv')
    t.to_csv(save_path + '\\tracking_data_' + dt_string + '_' + add_info + '_ps' + str(ps) +
             '_minmass' + str(m_mass) + '_max_dis' + str(max_distance) + '_mem' + str(mem) + '.csv')

    t1 = tp.filter_stubs(t, min_points)
    # Compare the number of particles in the unfiltered and filtered data.
    print('Before:', t['particle'].nunique())
    print('After:', t1['particle'].nunique())
    print(time.time() - start, ' s')


def particle_velocity(path_csv, min_frames,  path_save = None, pixel_density= 1628 ,fps = 100, min_velocity = 0.05, get_avg_speed = True, plot = False):

    t = pd.read_csv(path_csv)
    t[['v_x', 'v_y', 'v_tot']] = 0
    list_particles = list(t.particle.unique())
    filtered_particle_list = list()
    t2 = pd.DataFrame()
    for particles in list_particles:

        t_i = t[t['particle']== particles].sort_values(by='frame', ascending= True)
        tot_frame = t_i['frame'].iloc[-1] - t_i['frame'].iloc[0]
        if tot_frame != 0:
            v_x = (t_i['x'].iloc[-1] - t_i['x'].iloc[0])/tot_frame*fps/pixel_density
            v_y = (t_i['y'].iloc[-1] - t_i['y'].iloc[0]) / tot_frame * fps / pixel_density
            v_tot = np.sqrt(v_x**2 + v_y**2)
            if v_tot >= min_velocity:
                filtered_particle_list.append(particles)
                t_temp = t[t['particle'] == particles].assign(v_x=v_x, v_y=v_y, v_tot=v_tot)
                t2 = pd.concat([t2, t_temp])

    t2 = tp.filter_stubs(t2, min_frames)

    if path_save is not None:
        t2.to_csv(path_save + '\\' + os.path.basename(path_csv).replace('tracking_data_', 'velocity_data_'))

    if get_avg_speed:
        t_avg = t2.groupby('particle').mean()
        print(t_avg.loc[:, ['v_x', 'v_y', 'v_tot']].mean())

    # print(t2)

    # t3 = t.loc[t['particle'].isin(filtered_particle_list)]
    # t1 = tp.filter_stubs(t2, 40)

    # print(t2.head(10), t2.particle.head(10))
    # print(t2.groupby('particle').mean())

    if plot:
        plt.tight_layout()
        pl.figure_settings_documentation(colorscheme='color2')

        # plt.figure()
        tp.plot_traj(t2 , markersize=1)
        plt.tight_layout()

        plt.show()

    return t2




def plot_tracking (path_csv, min_frames ):

    t = pd.read_csv(path_csv)

    t1 = tp.filter_stubs(t, min_frames)

    print('Amount of particles:', t1['particle'].nunique())
    plt.figure()
    plt.tight_layout()
    pl.figure_settings_documentation(colorscheme='color2')

    tp.plot_traj(t1, markersize=1)
    plt.tight_layout()

    plt.show()

# adjust_tracking(test_frame, pixel_size)
# adjust_tracking(test_frame, pixel_size, minmass)
# track_particles(pixel_size, minmass, max_travel, memory, mframe)
plot_tracking(path_tracking_data, mframe)
# particle_velocity(path_tracking_data, min_frames= mframe, min_velocity = 0.1,  path_save= None, get_avg_speed= True, plot=True)