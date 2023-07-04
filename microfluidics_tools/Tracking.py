import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
import pims
import os
import trackpy as tp
import trackpy.linking as tpl
import pandas as pd
from datetime import datetime
import time
from tqdm import tqdm
import auxilliaries.plotting_library as pl

start = time.time()
path = r'E:\Processed_Data\Mass_flow\reduced\230628\10x_snail_1to2785_SeraMP_ITO_d1_50mm_top_M4_f600to650_reduced\\'
# path = r"C:\work\Master_Thesis\Data\Mass Flow\reduced\10x_30deg_160mm_1to2785_SeraMP_ITO_d1_50mm_top_noM_f2000to2200_reduced\\"
path_tracking_data = r"C:\work\Master_Thesis\Data\Tracking_Data\tracking_data_29_06_2023_14_55_Mass_flow_top_M3_ps13_minmass1000000_max_dis30_mem5.csv"
# path_tracking_data = r'E:\Tracking_Data\tracking_data_26_06_2023_16_20_Mass_flow_Top_NoM_ps13_minmass1000000_max_dis40_mem5.csv'
path_velocity_data = r'C:\work\Master_Thesis\Data\Tracking_Data\velocity_data_min_v50um_s_mframe20_29_06_2023_14_55_Mass_flow_top_M3_ps13_minmass1000000_max_dis30_mem5.csv'
# save_path = r'E:\Tracking_Data'
save_path = r'C:\work\Master_Thesis\Data\Tracking_Data'
add_info = 'Mass_flow_top_M4'
# frames = pims.open(path + '*.tif')
pixel_size = 13
minmass = 1e6
max_travel = 30
memory = 5
tpl.Linker.MAX_SUB_NET_SIZE = 40
test_frame = 25

mframe = 20

tp.quiet()


def adjust_tracking (test_frame, ps, m_mass = None):

    f = tp.locate(frames[test_frame], ps, invert=True, minmass= m_mass, characterize = False, engine = 'numba')
    tp.annotate(f, frames[test_frame])
    #
    print(len(f))

    fig, ax = plt.subplots()
    ax.hist(f['mass'], bins=20)

    # Optionally, label the axes.
    ax.set(xlabel='mass', ylabel='count')

    plt.show()


def track_particles(ps, m_mass, max_distance, mem, min_points):

    f = tp.batch(frames[1:], ps, minmass=m_mass, invert=True, processes=1, characterize = False, engine = 'numba')
    t = tp.link(f, max_distance, memory=mem)

    dt_string = datetime.now().strftime("%d_%m_%Y_%H_%M")
    f.to_csv(save_path + '\\recognition_data_' + dt_string + '_' + add_info + '.csv')
    t.to_csv(save_path + '\\tracking_data_' + dt_string + '_' + add_info + '_ps' + str(ps) +
             '_minmass' + str(int(m_mass)) + '_max_dis' + str(max_distance) + '_mem' + str(mem) + '.csv')

    t1 = tp.filter_stubs(t, min_points)
    # Compare the number of particles in the unfiltered and filtered data.
    print('Before:', t['particle'].nunique())
    print('After:', t1['particle'].nunique())
    print((time.time() - start)/60, ' min')


def tot_particle_velocity(path_csv, min_frames, pixel_density= 1628 ,fps = 100, min_velocity = 0.01):
    # prints velocity by total displacement

    t = pd.read_csv(path_csv)
    t[['v_x', 'v_y', 'v_tot']] = 0
    t = tp.filter_stubs(t, min_frames)
    t = t.rename_axis('Index')
    list_particles = list(t.particle.unique())
    filtered_particle_list = list()
    t2 = pd.DataFrame()

    for particles in tqdm(list_particles):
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

    t_avg = t2.groupby('particle').mean()
    print(t_avg.loc[:, ['v_x', 'v_y', 'v_tot']].mean())

    print('Amount of particles:', t2['particle'].nunique())

    return t2


def particle_velocity (path_csv, min_frames,  path_save, pixel_density= 1628 ,fps = 100, min_velocity = 0.01):

    t = pd.read_csv(path_csv)
    t[['v_x', 'v_y', 'abs_v_tot']] = 0

    # filters dataframe from low particle data for faster calculation
    df_bool = t.particle.value_counts()
    t_red = t[t.particle.isin(df_bool[df_bool > 3].index)]

    # further filters data by min_frames to reduce computational time
    t_red = tp.filter_stubs(t_red, min_frames)
    t_red = t_red.rename_axis('Index')
    t_red = t_red.reset_index(drop=True)

    list_particles = list(t_red.particle.unique())
    filtered_particle_list = list()
    t2 = pd.DataFrame()

    for particles in tqdm(list_particles):
        t_i = t_red[t_red['particle'] == particles].sort_values(by='frame', ascending= True)
        tot_frame = t_i['frame'].iloc[-1] - t_i['frame'].iloc[0]
        # print(tot_frame)

        v_x_tot = (t_i['x'].iloc[-1] - t_i['x'].iloc[0]) / tot_frame * fps / pixel_density
        v_y_tot = (t_i['y'].iloc[-1] - t_i['y'].iloc[0]) / tot_frame * fps / pixel_density
        v_tot = np.sqrt(v_x_tot ** 2 + v_y_tot ** 2)

        if v_tot >= min_velocity:
            filtered_particle_list.append(particles)

            for i in range (len(t_i)-1):
                delta_frame = (t_i['frame'].iloc[i+1] - t_i['frame'].iloc[i])
                v_x = (t_i['x'].iloc[i+1] - t_i['x'].iloc[i])/delta_frame*fps/pixel_density
                v_y = (t_i['y'].iloc[i + 1] - t_i['y'].iloc[i]) / delta_frame * fps / pixel_density
                t_i.iloc[[i+1]] = t_i.iloc[[i+1]].assign(v_x=v_x, v_y=v_y, abs_v_tot=v_tot)
                t2 = pd.concat([t2, t_i.iloc[[i]]])
            t2 = pd.concat([t2, t_i.iloc[[-1]]])

    print('remaining particles:', len(filtered_particle_list))

    t2.to_csv(path_save + '\\' + os.path.basename(path_csv).replace('tracking_data_', 'velocity_data_' + 'min_v'
                                                                        + str(int(min_velocity*1000)) + 'um_s_mframe'
                                                                        + str(mframe) + '_'))
    return t2


def plot_velocity_hist (path_velocity_data):

    t = pd.read_csv(path_velocity_data)
    t_avg = t[t['abs_v_tot'] != 0]
    t_avg = t_avg.groupby('particle').mean()
    bin_size = int(len(t_avg) / 3)

    print(t_avg.loc[:, ['v_x', 'v_y', 'abs_v_tot']].mean())
    fig, axs = plt.subplots(1, 3)
    axs[0].hist(t_avg.v_x, bins=bin_size, edgecolor='black')
    axs[0].set_title('Avg v_x')
    axs[1].hist(t_avg.v_y, bins=bin_size, edgecolor='black')
    axs[1].set_title('Avg v_y')
    axs[2].hist(t_avg.abs_v_tot, bins=bin_size, edgecolor='black')
    axs[2].set_title('Avg abs_v_tot')

def plot_acc (path_velocity_data):

    t = pd.read_csv(path_velocity_data)
    # sns.lineplot(data = t2, x = 'frame', y = 'v_x', hue = 'particle')
    # print(t2.head(10))
    # t2 = t2.reset_index(drop=True)

    t2 = t[t['abs_v_tot'] != 0]
    # sns.lineplot(data=t2, x='frame', y='v_x', hue = 'particle', palette = sns.color_palette("Spectral", as_cmap=True))
    g = sns.FacetGrid(data=t2, col='particle', col_wrap=8)
    g.map(sns.lineplot, 'frame', 'v_x')
    plt.subplots_adjust(left=0.05, bottom=0.05, top=0.98, right=0.98)
    h = sns.FacetGrid(data=t2, col='particle', col_wrap=8)
    h.map(sns.lineplot, 'frame', 'v_y')
    plt.subplots_adjust(left=0.05, bottom=0.05, top=0.98, right=0.98)


def plot_trajectory (path_csv, min_frames ):

    t = pd.read_csv(path_csv)

    t1 = tp.filter_stubs(t, min_frames)
    # t1 = tot_particle_velocity(path_csv, min_frames= mframe, min_velocity = 0.05)

    print('Amount of particles:', t1['particle'].nunique())
    plt.figure()
    plt.tight_layout()
    pl.figure_settings_documentation(colorscheme='color2')
    # plt.figure()
    plt.ylim(0, 2048)
    plt.xlim(0, 2048)
    plt.subplots_adjust(left=0.15, bottom=0.15, top=0.9, right=0.9)
    tp.plot_traj(t1, markersize=1)

    # plt.show()

# adjust_tracking(test_frame, pixel_size)
# adjust_tracking(test_frame, pixel_size, minmass)
# track_particles(pixel_size, minmass, max_travel, memory, mframe)
# plot_trajectory(path_tracking_data, mframe)
# particle_velocity(path_tracking_data, min_frames= mframe, path_save= save_path, min_velocity= 0.05)
plot_trajectory(path_velocity_data, mframe)
# plot_velocity_hist(path_velocity_data)
# plot_acc (path_velocity_data)
# tot_particle_velocity(path_tracking_data, min_frames= mframe, min_velocity = 0.05)

plt.show()