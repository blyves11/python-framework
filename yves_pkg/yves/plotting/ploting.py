from data_analysis.bipotentiostat import Bipot_Measurement
from auxilliaries.plotting_library import standard_figure_settings
import matplotlib.pylab as plt

directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB040\\'
names = ['1','2','3']
# directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB037\\'
# # names = ['3','4','5','6','7']
# # ['18','16','14','13','11','10','9']
# x_axis = [0.1,0.1,0.1,0.1,0.1,
#           0.05,0.025,0.01]
# #       1.08*10**6,1.08*10**6,1.08*10**6,1.08*10**6,
# #       1.08*10**8]
# #
# area_list = []
i = -1
# #
# x = [[-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3],
#      [-0.2,-0.1,0.25,0.3]]
# #              [-0.1,0,0.5,0.6],
#     #              [-0.25,-0.1,0.25,0.5],
#     #              [-0.25,-0.05,0.15,0.25],
#     #              [-0.25,-0.1,0.25,0.4],
#     #              [-0.2,-0.1,0.15,0.25],
#     #              [-0.25,-0.1,0.2,0.4]]
#     x = [
#          [-0.2,0,0.3,0.4],
#          [-0.2,0,0.3,0.4],
#          [-0.2,0,0.3,0.4],
#          [-0.2,0,0.3,0.4],
#          [-0.2,-0,0.3,0.4],
#          [-0.2,0,0.3,0.4],
#          [-0.2,0,0.3,0.4],
#          [-0.2,0,0.3,0.4],
#          [-0.2,0,0.3,0.4]]
#
#
#
#
for name in names:
    i = i + 1
    fname = 'Strip ' + str(name)+ '\\Strip '+ str(name)
    sig = Bipot_Measurement(directory,fname)



    P_WE1_cv = sig.P_WE1[(sig.line_number >= 7)]
    c1_cv    = sig.curr1[(sig.line_number >= 7)]
    c2_cv    = sig.curr2[(sig.line_number >= 7)]

    plt.plot(P_WE1_cv[P_WE1_cv>-0.7],c1_cv[P_WE1_cv>-0.7], label = name)

    # area_list.append(sig.area_under_the_curve(x[i],line_number=11))
#
# #
plt.legend()
plt.show()
# standard_figure_settings()
# fig = plt.figure()
# plt.plot(x_axis,area_list)
# plt.xlabel('Gold Particle Density [OD]')
# # plt.xlabel('Gold Particle Density $\\left[\\frac{1}{\\rm{mm}^2}\\right]$')
# plt.ylabel('Area under peak')
# fig.savefig(directory + 'automatic readout'+ '.png', format = 'png', dpi = 300)
# plt.show()


directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB036\\Strip 3\\'
fname = 'Strip 3'

sig = Bipot_Measurement(directory,fname)

P_WE1_cv_ref = sig.P_WE1[(sig.line_number <= 4)]
c1_cv_ref    = sig.curr1[(sig.line_number <= 4)]
c2_cv_ref    = sig.curr2[(sig.line_number <= 4)]


P_WE1_cv = sig.P_WE1[(sig.line_number >= 7)]
c1_cv    = sig.curr1[(sig.line_number >= 7)]
c2_cv    = sig.curr2[(sig.line_number >= 7)]




fig = plt.figure()
# # #     plt.subplot(4,1,1)
plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c1_cv_ref[P_WE1_cv_ref>-1])
plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1])
fig.savefig(directory + 'ref and data.png', format ='png', dpi =150)
plt.show()


# # #     # plt.ylim((np.min(c1_cv), np.max(sig.curr1[sig.line_number ==5])))
# # #     # plt.ylim((3.22e-10,4e-10))
# # #     # plt.plot(P_WE1_cv_b,c1_cv_b)
fig3 = plt.figure()
plt.subplot(4,1,1)
plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c1_cv_ref[P_WE1_cv_ref>-1])
plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1])
plt.subplot(4,1,2)
plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c2_cv_ref[P_WE1_cv_ref>-1])
plt.plot(P_WE1_cv[P_WE1_cv>-1],c2_cv[P_WE1_cv>-1])
plt.subplot(4,1,3)
plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c1_cv_ref[P_WE1_cv_ref>-1]+c2_cv_ref[P_WE1_cv_ref>-1])
plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1]+c2_cv[P_WE1_cv>-1])
plt.subplot(4,1,4)
plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c1_cv_ref[P_WE1_cv_ref>-1]-c2_cv_ref[P_WE1_cv_ref>-1])
plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1]-c2_cv[P_WE1_cv>-1])
fig3.savefig(directory + 'all.png', format ='png', dpi =150)
plt.show()
