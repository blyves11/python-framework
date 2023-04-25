from matplotlib import pyplot as plt
import pims
import trackpy as tp
from datetime import datetime


path = r"C:\work\Master_Thesis\Scripts\result\4x_18_mul_min_ry_mag_3_edited_compressed\\"
save_path = r'C:\work\Master_Thesis\Scripts\result'
add_info = 'ry_mag'
frames = pims.open(path + '*.tif')

tp.quiet()
f = tp.batch(frames[1:], 13, minmass=2500, invert=True, processes=1)
# tp.annotate(f, frames[25])
#
# fig, ax = plt.subplots()
# ax.hist(f['mass'], bins=20)
#
# # Optionally, label the axes.
# ax.set(xlabel='mass', ylabel='count')
#
t = tp.link(f, 5, memory=5)

dt_string = datetime.now().strftime("%d_%m_%Y_%H_%M")
f.to_csv(save_path + '\\recognition_data_' + dt_string + '_' + add_info + '.csv')
t.to_csv(save_path + '\\tracking_data_' + dt_string + '_' + add_info + '.csv')

t1 = tp.filter_stubs(t, 5)
# Compare the number of particles in the unfiltered and filtered data.
print('Before:', t['particle'].nunique())
print('After:', t1['particle'].nunique())

plt.figure()
tp.plot_traj(t1)
plt.show()
