from matplotlib import pyplot as plt
import pims
import trackpy as tp
import pandas as pd
from datetime import datetime
import time

start = time.time()
path = r"C:\work\Master_Thesis\Scripts\result\4x90mm_Cube_1to2785_SeraMP_d1_10mm_reduced_crop\\"
path_tracking_data = r"C:\work\Master_Thesis\Scripts\result\tracking_data_07_06_2023_18_40_Particle_assembly_test_ps5_minmass100000_max_dis30_mem150.csv"
save_path = r'C:\work\Master_Thesis\Scripts\result'
add_info = 'Particle_assembly_test'
frames = pims.open(path + '*.tif')
pixel_size = 11
minmass = 400000
max_travel = 30
memory = 150

mframe = 40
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


def merge_tracking_data ():
    # merge individual filtered tracking data
    return 0


def plot_tracking (path_csv, min_frames ):

    t = pd.read_csv(path_csv)

    t1 = tp.filter_stubs(t, min_frames)

    print('Amount of particles:', t1['particle'].nunique())

    plt.figure()
    tp.plot_traj(t1)
    plt.show()

# adjust_tracking(test_frame, pixel_size)
# adjust_tracking(test_frame, pixel_size, minmass)
# track_particles(pixel_size, minmass, max_travel, memory, mframe)
plot_tracking(path_tracking_data, mframe)
