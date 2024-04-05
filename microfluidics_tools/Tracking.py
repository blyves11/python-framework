import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
import pims
import os
import trackpy as tp
import trackpy.linking as tpl
import trackpy.predict
import pandas as pd
import time
from tqdm import tqdm
import auxilliaries.plotting_library as pl
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
import matplotlib.font_manager as fm



start = time.time()
dist = 'no_magnet_speed'
path = r'E:\Processed_Data\231127_YC\noMag_Speed\10x_AP_4to1125_SeraMP_noM_4_0mms_t_f1to200_0\\'
# path = r"C:\work\Master_Thesis\Data\Mass Flow\reduced\10x_30deg_160mm_1to2785_SeraMP_ITO_d1_50mm_top_noM_f2000to2200_reduced\\"
path_tracking_data = r"C:\work\MA\Processed_Data\Tracking_Data\tracking_data_f11_199_no_magnet_speed_ps19_minmass15000_max_dis35_mem3.csv"
# path_tracking_data = r'E:\Tracking_Data\tracking_data_26_06_2023_16_20_Mass_flow_Top_NoM_ps13_minmass1000000_max_dis40_mem5.csv'
path_velocity_data = r'C:\work\MA\Processed_Data\Tracking_Data\velocity_data_min_v100um_s_mframe3_f11_199_no_magnet_speed_ps19_minmass15000_max_dis35_mem3.csv'
# save_path = r'E:\Tracking_Data'
save_path = r'C:\work\MA\Processed_Data\Tracking_Data'
pixel_size = 17
minmass = 7000
max_travel = 35
memory = 3
tpl.Linker.MAX_SUB_NET_SIZE = 35
test_frame = 50

# for filtering
mframe = 3

tp.quiet()

@trackpy.predict.predictor
def predict(t1, particle):
    # This is supposed to be close to the velocity in fakeframe().
    # Note that the default order for coordinates in trackpy is (y, x).
    # You will rarely have to know this unless you are doing something
    # nerdy like making your own predictor.
    velocity = np.array((0, 10))  # (v_y, v_x)
    print(particle.pos, particle.t)
    return particle.pos + velocity * (t1 - particle.t)

@trackpy.predict.predictor
def rhp_predictor(t1, particle):
    return particle.pos + np.array((0, 10))

@trackpy.predict.predictor
def ch_predictor (t1, particle):
    chp = trackpy.predict.ChannelPredict(0.5, 'x', minsamples=3)
    return chp.predict(t1, particle)


def adjust_tracking (test_frame, path, ps, m_mass = None, scalebar=False):
    fontprops = fm.FontProperties(size=18)

    frames = pims.open(path + '*.tif')
    fig, ax = plt.subplots()
    f = tp.locate(frames[test_frame], ps, invert=False, minmass= m_mass, characterize = False, engine = 'numba')
    tp.annotate(f, frames[test_frame], plot_style={'markersize': 1.1, 'alpha': 0.3, 'linewidth':1, 'color':'darkred'}, ax = ax)
    ax.set_axis_off()
    if scalebar:
        scalebar = AnchoredSizeBar(ax.transData,
                                   400, '$250 \mu m$', 'lower right',
                                   pad=0.5,
                                   color='white',
                                   frameon=False,
                                   size_vertical=10,
                                   fontproperties=fontprops)

        ax.add_artist(scalebar)

    # plt.savefig(r'F:\MA\Processed_Data\231121_YC\noMag\Seg_noMag_4_0mms.png', dpi=300, bbox_inches='tight', pad_inches=0)

    #
    print(len(f))


    ax.hist(f['mass'], bins=20)

    # Optionally, label the axes.
    ax.set(xlabel='mass', ylabel='count')


    plt.savefig(fname= f'{path}\segmented\{test_frame}.png', dpi=200,bbox_inches='tight', pad_inches = 0)
    # plt.show()


def track_particles(start_frame, end_frame, ps, m_mass, max_distance, mem, min_points, predictor = None, add_info = ''):

    f = tp.batch(frames[start_frame:end_frame], ps, minmass=m_mass, invert=False, processes=1, characterize = False, engine = 'numba')
    if predictor is None:
        t = tp.link(f, max_distance, memory=mem)
    else:
        pred = predictor
        t = pred.link_df(f, max_distance, memory=mem)

    # dt_string = datetime.now().strftime("%d_%m_%Y_%H_%M")
    f.to_csv(save_path + '\\recognition_data_' + 'f' + str(start_frame) + '_' + str(end_frame) + '_' + add_info + '.csv')
    t.to_csv(save_path + '\\tracking_data_' + 'f' + str(start_frame) + '_' + str(end_frame) + '_' + add_info + '_ps' + str(ps) +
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


def particle_velocity (path_csv, min_frames,  path_save, pixel_density= 1600 ,fps = 100, min_velocity = 0.01):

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
    t2 = pd.DataFrame().astype('float')

    for particles in tqdm(list_particles):
        t_i = t_red[t_red['particle'] == particles].sort_values(by='frame', ascending= True)
        tot_frame = t_i['frame'].iloc[-1] - t_i['frame'].iloc[0]
        # print(tot_frame)

        v_x_tot = (t_i['x'].iloc[-1] - t_i['x'].iloc[0]) / tot_frame * fps / pixel_density
        v_y_tot = (t_i['y'].iloc[-1] - t_i['y'].iloc[0]) / tot_frame * fps / pixel_density
        v_tot = np.sqrt(v_x_tot ** 2 + v_y_tot ** 2)

        # print(t_i['x'].iloc[-1] - t_i['x'].iloc[0])


        if v_tot >= min_velocity:
            filtered_particle_list.append(particles)

            for i in range (len(t_i)-1):
                delta_frame = (t_i['frame'].iloc[i+1] - t_i['frame'].iloc[i])
                t_i= t_i.astype(float)
                v_x = (t_i['x'].iloc[i+1] - t_i['x'].iloc[i])/delta_frame*fps/pixel_density
                v_y = (t_i['y'].iloc[i + 1] - t_i['y'].iloc[i]) / delta_frame * fps / pixel_density
                t_i.iloc[[i+1]] = t_i.iloc[[i+1]].assign(v_x=v_x, v_y=v_y, abs_v_tot=v_tot)
                t2 = pd.concat([t2, t_i.iloc[[i]]])
            t2 = pd.concat([t2, t_i.iloc[[-1]]])

    print('remaining particles:', len(filtered_particle_list))

    t2.to_csv(path_save + '\\' + os.path.basename(path_csv).replace('tracking_data_', 'velocity_data_' + 'min_v'
                                                                        + str(int(min_velocity*1000)) + 'um_s_mframe'
                                                                        + str(min_frames) + '_'))
    return t2


def plot_velocity_hist (path_velocity_data,  subplot_title):

    t = pd.read_csv(path_velocity_data)
    t = t[t['abs_v_tot'] != 0]
    t_median = t.groupby('particle').median()
    t_avg = t.groupby('particle').mean()
    bin_size = int(len(t_avg) / 20)

    print('Average velocity:\n',t_avg.loc[:, ['v_x', 'v_y']].mean())
    print('Median velocity:\n',t_median.loc[:, ['v_x', 'v_y']].median())
    print('Average total displacement velocity:\n', t_avg.loc[:, ['abs_v_tot']].mean())
    fig, axs = plt.subplots(2, 3)
    fig.suptitle(subplot_title)
    axs[0, 0].hist(t_avg.v_x, bins=bin_size, edgecolor='black')
    axs[0, 0].set_title('Avg v_x')
    axs[0, 0].axvline(t_avg.loc[:, ['v_x']].mean()[0], c = 'red', linestyle = '--')
    axs[0, 1].hist(t_avg.v_y, bins=bin_size, edgecolor='black')
    axs[0, 1].set_title('Avg v_y')
    axs[0, 1].axvline(t_avg.loc[:, ['v_y']].mean()[0], c = 'red', linestyle = '--')
    axs[0, 2].hist(t_avg.abs_v_tot, bins=bin_size, edgecolor='black')
    axs[0, 2].set_title('Avg abs_v_tot')
    axs[0, 2].axvline(t_avg.loc[:, ['abs_v_tot']].mean()[0], c = 'red', linestyle = '--')
    axs[1, 0].hist(t_median.v_x, bins=bin_size, edgecolor='black')
    axs[1, 0].set_title('Median v_x')
    axs[1, 0].axvline(t_median.loc[:, ['v_x']].median()[0], c = 'red', linestyle = '--')
    axs[1, 1].hist(t_median.v_y, bins=bin_size, edgecolor='black')
    axs[1, 1].set_title('Median v_y')
    axs[1, 1].axvline(t_median.loc[:, ['v_y']].median()[0], c = 'red', linestyle = '--')
    axs[1, 2].hist(t.particle, bins=bin_size, edgecolor='black')
    axs[1, 2].set_title('unique particles: ' + str(len(t.particle.unique())))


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

def plot_velocity_p_frame (path_velocity_data, filter_negative_values = True):
    t = pd.read_csv(path_velocity_data)

    t2 = t[t['abs_v_tot'] != 0]

    plt.tight_layout()
    pl.figure_settings_documentation(colorscheme='color2')
    if filter_negative_values:
        t2 = t2[t2['v_x'] > 0]
        plt.title('Without negative datapoints')
    else:
        plt.title('With negative datapoints')
    v_median = t2.groupby('frame').median()
    v_med_par = t2.groupby('particle').median()
    # print(v_median.v_x)
    v_med_avg = v_median.loc[:, 'v_x'].mean()
    # 5

    # df_bool = t.particle.value_counts()
    # t2 = t2[t2.particle.isin(df_bool[df_bool > 3].index)]
    # list_particles = list(t2.particle.unique())
    #
    # for particle in list_particles:
    #     try:
    #         par = t2[t2['particle'] == particle]
    #         y = par['v_x'].to_numpy()
    #         x = par['frame'].to_numpy()
    #         # assemble matrix A
    #         A = np.vstack([x, np.ones(len(x))]).T
    #
    #         # turn y into a column vector
    #         y = y[:, np.newaxis]
    #
    #         alpha = np.dot((np.dot(np.linalg.inv(np.dot(A.T, A)), A.T)), y)
    #         # plt.plot(x, y, 'b.')
    #         plt.plot(x, alpha[0] * x + alpha[1], 'r')
    #         # print(alpha)
    #     except:
    #         print('not working')

    # print(t2.particle)

    plt.plot(v_median.index, v_median.v_x, linestyle = '-')
    # plt.boxplot(t2.v_x)
    plt.axhline(v_med_avg, linestyle = '-.', color = 'red')
    plt.text(len(v_median),v_med_avg, '$\mu$: ' + "{:.2f}".format(v_med_avg), color="red", ha="left", va="bottom")
    plt.ylabel('v_x_median [mm/s]')
    plt.xlabel('frame')

    plt.tight_layout()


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
# track_particles(pixel_size, minmass, max_travel, memory, mframe , predictor = tp.predict.ChannelPredict(10, 'x', minsamples=3))
# track_particles(11, 199, pixel_size, minmass, max_travel, memory, mframe, add_info = dist)
# plot_trajectory(path_tracking_data, min_frames = mframe)
# particle_velocity(path_tracking_data, min_frames= 3, path_save= save_path, min_velocity= 0.1)
# plot_trajectory(path_velocity_data, min_frames = mframe)
# plot_velocity_hist(path_velocity_data, 'noMag_1.5mms')
# plot_velocity_p_frame(path_velocity_data,filter_negative_values=False)
# plot_acc (path_velocity_data)
# tot_particle_velocity(path_tracking_data, min_frames= mframe, min_velocity = 0.1)


# source = r"E:\Processed_Data\231211_YC"
source = r'F:\MA\Processed_Data\231121_YC'
# source = r'F:\MA\\Data\231121_YC'
sub_dir = r"\noMag\\"
# print (alldirlist)
pixel_size = 15
minmass = 8000
# list_folder =['noMag_Speed', 'noMag', 'Cube5', 'Cube12P','Cube12PerpP', 'Cube12Axis', 'Cuboid10','Cuboid30', 'Cube12P_Speed', 'Cuboid10_Speed']
for i in range (0,189):
    adjust_tracking(i, source +sub_dir+'10x_AP_4to1125_SeraMP_noM_0_75mms_t_f1to200_0\\' ,pixel_size, minmass, scalebar=True)

# plt.show()

