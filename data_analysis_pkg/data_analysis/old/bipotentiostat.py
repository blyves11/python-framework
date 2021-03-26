import numpy as np
import matplotlib.pyplot as plt
import csv
from scipy.optimize import curve_fit
from scipy import interpolate


class Bipot_Measurement():

    """most likely current 22 should be substracted from current 1"""
    def __init__(self, directory, fname):
        self.directory = directory
        self.fname = fname

        self.load_data()

    def load_data(self):

        self.data = np.loadtxt(self.directory + self.fname + '.tsv', delimiter= '\t', dtype = str)

        for i in range(np.shape(self.data)[0]):
            for j in range(np.shape(self.data)[1]):

                self.data[i,j] = self.data[i,j].replace(',','.')
                self.data[i,j] = self.data[i,j].replace('E','e')

                if self.data[i,j] == '':
                    self.data[i,j] = '0'


        self.data =self.data.astype(float)
        # wtf =           self.data[0]
        # self.pot1 =          self.data[1]
        # self.pot2 =          self.data[2]
        # self.curr1 =         self.data[3]
        # self.curr2 =         self.data[4]
        # self.curr3 =         self.data[5]
        # self.line_number =   self.data[6]
        # self.dt =            self.data[7]


        self.pot1 =          self.data[0]
        self.pot2 =          self.data[1]
        self.curr1 =         self.data[2]
        self.curr2 =         self.data[3]
        self.line_number =   self.data[4]
        self.dt =            self.data[5]



        self.P_WE1 = self.pot1 + self.pot2
        self.P_WE2 = self.pot2

    def save_plot_data(self,line_number_set):



        P_WE1_cv = sig.P_WE1[(self.line_number >= line_number_set)]
        c1_cv    = sig.curr1[(self.line_number >= line_number_set)]
        c2_cv    = sig.curr2[(self.line_number >= line_number_set)]

        save = np.asarray([P_WE1_cv, c1_cv, c2_cv])

        np.savetxt(self.directory + self.fname + 'plot.txt', save, delimiter='\t')


    def area_under_the_curve(self,inderpolation_interval,line_number):

        curr1 = self.curr1[self.line_number == line_number]
        pot1 = self.pot1[self.line_number == line_number]

        # plt.plot(self.line_number)
        # plt.show()
        # plt.plot(pot1, curr1)
        # plt.show()

        f = lambda x,a,b: a + b * x

        start_fitting_region      = np.argmin(np.abs(pot1 - inderpolation_interval[0]))
        stop_fitting_region       = np.argmin(np.abs(pot1 - inderpolation_interval[1]))
        restart_fitting_region    = np.argmin(np.abs(pot1 - inderpolation_interval[2]))
        end_fitting_region        = np.argmin(np.abs(pot1 - inderpolation_interval[3]))



        fitting_region_V = np.hstack((pot1[start_fitting_region:stop_fitting_region],pot1[restart_fitting_region:end_fitting_region ]))
        fitting_region_c = np.hstack((curr1[start_fitting_region:stop_fitting_region],curr1[restart_fitting_region:end_fitting_region ]))


        # plt.plot(fitting_region_V ,fitting_region_c)
        # plt.show()

        popt, conv = curve_fit(f,fitting_region_V ,fitting_region_c)

        print(popt)
        # plt.plot(fitting_region_V ,fitting_region_c)
        # plt.show()





        start_analization_region = np.argmin(np.abs(pot1 - min(inderpolation_interval)))
        end_analization_region = np.argmin(np.abs(pot1 - max(inderpolation_interval)))

        area_under_curve = np.sum(curr1[start_analization_region:end_analization_region] \
                           - f(curr1[start_analization_region:end_analization_region], popt [0], popt[1]))
        # plt.plot(pot1[pot1>-0.9],curr1[pot1>-0.9])
        # plt.plot(pot1[start_analization_region:end_analization_region],f(pot1[start_analization_region:end_analization_region], popt [0], popt[1]))
        # plt.show()
        return area_under_curve



if __name__ == '__main__':
#     directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB034\Strip 18\\'
# # #     directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB024 ()\\Strip 22\\'
# # # # #    directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB015 (Electrode side)\Strip ' + str(i)+'\\'
# # # #     directory = 'C:\\Users\\blyve\Documents\PHD\Potentiostat\Data\YB024\\Strip 17\\'
#     fname1 = 'Strip 18'
# # # #     # #fname1 = 'Strip ' + str(i)5
# # # #     #
#     sig = Bipot_Measurement(directory,fname1)

    from auxilliaries.plotting_library import standard_figure_settings
    directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB035 (Reproducibility check plating)\\'
    names = ['1','3','5','6','7','8','9','10']
# # ['18','16','14','13','11','10','9']
    x_axis = [0.1,0.1,0.1,0.1,0.1,
              0.05,0.025,0.01]
#       1.08*10**6,1.08*10**6,1.08*10**6,1.08*10**6,
#       1.08*10**8]
#
    area_list = []
    i = -1
#
    x = [[-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3],
         [-0.2,-0.1,0.25,0.3]]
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



        # P_WE1_cv = sig.P_WE1[(sig.line_number >= 7)]
        # c1_cv    = sig.curr1[(sig.line_number >= 7)]
        # c2_cv    = sig.curr2[(sig.line_number >= 7)]

        # plt.plot(P_WE1_cv[P_WE1_cv>-0.7],c1_cv[P_WE1_cv>-0.7], label = name)
        area_list.append(sig.area_under_the_curve(x[i],line_number=11))
#
# #
#     plt.legend()
#     plt.show()
    standard_figure_settings()
    fig = plt.figure()
    plt.plot(x_axis,area_list)
    plt.xlabel('Gold Particle Density [OD]')
    # plt.xlabel('Gold Particle Density $\\left[\\frac{1}{\\rm{mm}^2}\\right]$')
    plt.ylabel('Area under peak')
    fig.savefig(directory + 'automatic readout'+ '.png', format = 'png', dpi = 300)
    plt.show()

# # #     #
# # #     #
# # #     # # back = Bipot_Measurement(directory,fname1)
# # #     #
# # #     # # P_WE1_cv = sig.P_WE1[(sig.line_number == 5) | (sig.line_number == 6)]
#     plt.plot(sig.line_number)
#     plt.show()
# # #     # sig.save_plot_data(7)
# # #     # data=np.loadtxt(directory + fname1 + 'plot.txt')
# # #     # plt.plot(data[0],data[1])
# # #
# #     # for i in range(23,24):
# #     #     directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB023 (Check if plating is an issue for Bipot)\\Strip ' + str(i)
# #     #     fname1 = '\\Strip ' + str(i)
# #     #     sig = Bipot_Measurement(directory,fname1)
# #     #     sig.save_plot_data(7)
# #     #     data=np.loadtxt(directory + fname1 + 'plot.txt')
# #
# # #
# # #
# # #     # c1_cv    = sig.curr1[(sig.line_number == 5) | (sig.line_number == 6)]
# # #     # c2_cv    = sig.curr2[(sig.line_number == 5) |  (sig.line_number == 6)]
# # #
    P_WE1_cv_ref = sig.P_WE1[(sig.line_number <= 4)]
    c1_cv_ref    = sig.curr1[(sig.line_number <= 4)]
    c2_cv_ref    = sig.curr2[(sig.line_number <= 4)]


    P_WE1_cv = sig.P_WE1[(sig.line_number >= 7)]
    c1_cv    = sig.curr1[(sig.line_number >= 7)]
    c2_cv    = sig.curr2[(sig.line_number >= 7)]





# # #
# # #     P_WE1_cv = sig.P_WE1[(sig.line_number >= np.max(sig.line_number)-2)]
# # #     c1_cv    = sig.curr1[(sig.line_number >= np.max(sig.line_number)-2)]
# # #     c2_cv    = sig.curr2[(sig.line_number >= np.max(sig.line_number)-2)]
# # #
# # #     # P_WE1_cv = sig.P_WE1
# # #     # c1_cv    = sig.curr1
# # #     # c2_cv    = sig.curr2
# # #
# # #     # c1_cv = (c2_cv1 - np.min(c2_cv1)) - (c1_cv1 - np.min(c1_cv1))
# # #     # c2_cv = c2_cv1 + c1_cv1
# # #
# # #
# # #     # P_WE1_cv = sig.P_WE1
# # #     # c1_cv    = sig.curr1
# # #     # c2_cv    = sig.curr2
# # #     #
# # #     # P_WE1_cv = sig.P_WE1[sig.P_WE1>-0.4]
# # #     # c1_cv    = sig.curr1[sig.P_WE1>-0.4]
# # #     # c2_cv    = sig.curr2[sig.P_WE1>-0.4]
# # #
# # #     # P_WE1_cv = P_WE1_cv_1[P_WE1_cv_1>-0]
# # #     # c1_cv    = c1_cv[P_WE1_cv_1>-0]
# # #     # c2_cv    = c2_cv[P_WE1_cv_1>-0]
# # #
# # #
# # #     # c3_cv_b    = back.curr3[back.P_WE1>-0.4]
    fig = plt.figure()
# # #     plt.subplot(4,1,1)
    plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c1_cv_ref[P_WE1_cv_ref>-1])
    plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1])
    fig.savefig(directory + 'ref and data.png', format ='png', dpi =150)
    plt.show()

    reference = interpolate.interp1d(P_WE1_cv_ref,c1_cv_ref)

    fig_2 = plt.figure()
    plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1]-reference(P_WE1_cv[P_WE1_cv>-1]))
    fig_2.savefig(directory + 'corrected.png', format ='png', dpi =150)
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


#   plt.plot(P_WE1_cv[P_WE1_cv>-0.6],c2_cv[P_WE1_cv>-0.6]) # - c2_cv[np.argmin(np.abs(P_WE1_cv - 0))]
#     # # # plt.ylim(( np.min(sig.curr2[sig.line_number == 5]), np.max(c2_cv)))
#     # # # plt.ylim((-4e-10,-3e-10))
#     #
#     plt.subplot(4,1,3)
#     plt.plot(P_WE1_cv[P_WE1_cv>-0.6],c1_cv[P_WE1_cv>-0.6]+c2_cv[P_WE1_cv>-0.6])
#     plt.subplot(4,1,4)
#     plt.plot(P_WE1_cv[P_WE1_cv>-0.6],c1_cv[P_WE1_cv>-0.6]-c2_cv[P_WE1_cv>-0.6])
#     # #[P_WE1_cv>0]
#     # #
#     #
#     # # plt.plot(P_WE1_cv_b,c2_cv_b)
#
#
#     fig.savefig(directory + 'all.png', formt ='png', dpi =150)
#     plt.show()
# #
# # #
# # # # #
# # # #
# #     directory = 'C:\\Users\\blyve\Documents\PHD\Potentiostat\Data\YB023\\'
# #     names = ['Strip 2', 'Strip 7']
# #     label = ['0.5 V','0 V']
# # # # #
# # # # # #     directory = 'C:\\Users\\blyve\Documents\PHD\Potentiostat\Data\YB013\\'
# # # # # #     #
# # # # # #     names = ['Strip 2', 'Strip 23', 'Strip 25', 'Strip 26','Strip 28','Strip 15','Strip 27']
# # # # # #     label = ['10 OD', '2 OD', '1 OD', '0.5 OD', '0.2 OD', '0 OD', '0 OD']
# # # # # #     #[300,450,600,400,750,350,335,275]
# #     peak1 = []
# #     peak2 = []
# #     i=-1
# #     for name in names:
# #         i = i + 1
# #
# #         sig = Bipot_Measurement(directory + name + '\\',name)
# #         P_WE1_cv = sig.P_WE1[(sig.line_number >= np.max(sig.line_number)-2)]
# #         c1_cv    = sig.curr1[(sig.line_number >= np.max(sig.line_number)-2)]
# #         c2_cv    = sig.curr2[(sig.line_number >= np.max(sig.line_number)-2)]
# #         c3_cv    = sig.curr1[(sig.line_number >= np.max(sig.line_number)-2)]+sig.curr2[(sig.line_number >= np.max(sig.line_number)-2)]
# #         c4_cv    = sig.curr2[(sig.line_number >= np.max(sig.line_number)-2)]-sig.curr1[(sig.line_number >= np.max(sig.line_number)-2)]
# #         # P_WE1_cv = sig.P_WE1[sig.P_WE1>-0.6]
# #         # c1_cv    = sig.curr1[sig.P_WE1>-0.6]
# #         # c2_cv    = sig.curr2[sig.P_WE1>-0.6]
# #         # c3_cv    = sig.curr1[sig.P_WE1>-0.6]+sig.curr2[sig.P_WE1>-0.6]
# #         # c4_cv    = sig.curr2[sig.P_WE1>-0.6]-sig.curr1[sig.P_WE1>-0.6]
# #
# #         c1_cv_corrected = c1_cv-c1_cv[np.argmin(np.abs(P_WE1_cv - 0))]
# #         c2_cv_corrected = c2_cv-c2_cv[np.argmin(np.abs(P_WE1_cv - 0))]
# #         c3_cv_corrected = c3_cv-c3_cv[np.argmin(np.abs(P_WE1_cv - 0))]
# #         c4_cv_corrected = c4_cv-c4_cv[np.argmin(np.abs(P_WE1_cv - 0))]
# #
# #
# #         plt.subplot(4,1,1)
# #         plt.plot(P_WE1_cv,c1_cv_corrected,label = label[i])
# #         #     # plt.ylim((np.min(c1_cv), np.max(sig.curr1[sig.line_number ==5])))
# #         #     # plt.ylim((3.22e-10,4e-10))
# #         #     # plt.plot(P_WE1_cv_b,c1_cv_b)
# #         plt.subplot(4,1,2)
# #         plt.plot(P_WE1_cv,c2_cv_corrected,label = label[i] )
# #         plt.subplot(4,1,3)
# #         plt.plot(P_WE1_cv,c3_cv_corrected,label = label[i] )
# #         plt.subplot(4,1,4)
# #         plt.plot(P_WE1_cv,c4_cv_corrected,label = label[i] )
# #         # #     # plt.ylim(( np.min(sig.curr2[sig.line_number == 5]), np.max(c2_cv)))
# #         # plt.ylim((-4e-10,3e-10))
# #         #
#
#         # peak1.append(c1_cv_corrected[np.argmin(np.abs(P_WE1_cv - 0.55))])
#         # peak2.append(c2_cv_corrected[np.argmin(np.abs(P_WE1_cv - 0.55))])
#     #
#     # plt.legend()
#     # plt.show()
#     # plt.subplot(2,1,1)
#     # plt.plot(peak1,'o')
#     # plt.subplot(2,1,2)
#     # plt.plot(peak2,'o')
#     # plt.show()
# #
# # # #
# # # print('finished')
#
#
#
# #
# #     #
#     directory = 'C:\\Users\\blyve\Documents\PHD\Potentiostat\Data\YB024\\'
#
#     names = ['Strip 1','Strip 2', 'Strip 3','Strip 4','Strip 5', 'Strip 6','Strip 7','Strip 8','Strip 9','Strip 10',    'Strip 11', 'Strip 12', 'Strip 13', 'Strip 15', 'Strip 16', 'Strip 17', 'Strip 18','Strip 19','Strip 20','Strip 21','Strip 22']
#     label = ['20 mM', '20 mM', '20 mM', '20 mM', '20 mM', '20 mM', '20 mM', '20 mM', '20 mM', '20 mM',  '20 mM','5 mM', '5 mM', '5 mM', '5 mM', '20 mM',  '50 mM','50 mM','50 mM','50 mM','50 mM']
#     i = -1
#     for name in names:
#         i = i + 1
#         sig = Bipot_Measurement(directory + name + '\\',name)
#
#         P_WE1_cv_ref = sig.P_WE1[(sig.line_number <= 4)]
#         c1_cv_ref    = sig.curr1[(sig.line_number <= 4)]
#         c2_cv_ref    = sig.curr2[(sig.line_number <= 4)]
#
#
#         P_WE1_cv = sig.P_WE1[(sig.line_number >= 7)]
#         c1_cv    = sig.curr1[(sig.line_number >= 7)]
#         c2_cv    = sig.curr2[(sig.line_number >= 7)]
#
#
#         if label[i] =='5 mM':
#             col = 'C1'
#         elif label[i] =='20 mM':
#             col = 'C2'
#         elif label[i] =='50 mM':
#             col = 'C3'
#
#         # plt.plot(P_WE1_cv[P_WE1_cv>-1],c1_cv[P_WE1_cv>-1],  color = col, label = label[i])
#         plt.plot(P_WE1_cv_ref[P_WE1_cv_ref>-1],c1_cv_ref[P_WE1_cv_ref>-1], color = col, label = label[i])
#
#
#
#     # plt.legend()
#     plt.show()
# # #
# #
    #
    # directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB023 (Check if plating is an issue for Bipot)\\'
    # names = ['Strip 19','Strip 20', 'Strip 21', 'Strip 23', 'Strip 24']
    # label = ['10 OD', '10 OD', '0 OD', '0 OD', '0 OD']
    # i = -1
    # for name in names:
    #     i = i + 1
    #     data = np.loadtxt(directory+ name +'\\' + name + 'plot.txt')
    #     plt.plot(data[0],data[1],label = label[i])
    #     print(i)
    # plt.legend()
    # plt.show()
    #
    # directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB023 (Check if plating is an issue for Bipot)\\'
    # names = ['Strip 2', 'Strip 7', 'Strip 11', 'Strip 15', 'Strip 16', 'Strip 19','Strip 20']
    # label = ['20 mM','20 mM','20 mM','20 mM','20 mM','5 mM', '5 mM']
    # i = -1
    # for name in names:
    #     i = i + 1
    #     data = np.loadtxt(directory+ name +'\\' + name + 'plot.txt')
    #     plt.plot(data[0],data[1],label = label[i])
    # plt.legend()
    # plt.show()

    # directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB023 (Check if plating is an issue for Bipot)\\'
    # names = ['Strip 19','Strip 20', 'Strip 21', 'Strip 23', 'Strip 24']
    # label = ['10 OD', '10 OD', '0 OD', '0 OD', '0 OD']
    # i = -1
    # for name in names:
    #     i = i + 1
    #     data = np.loadtxt(directory+ name +'\\' + name + 'plot.txt')
    #     plt.plot(data[0],data[1],label = label[i])
    #     print(i)
    # plt.legend()
    # plt.show()
    #
    # directory = 'Z:\\alex_yves\Experiments\Yves Blickenstorfer\YB023 (Check if plating is an issue for Bipot)\\'
    # names = ['Strip 2', 'Strip 7', 'Strip 11', 'Strip 15', 'Strip 16', 'Strip 19','Strip 20']
    # label = ['20 mM','20 mM','20 mM','20 mM','20 mM','5 mM', '5 mM']
    # i = -1
    # for name in names:
    #     i = i + 1
    #     data = np.loadtxt(directory+ name +'\\' + name + 'plot.txt')
    #     plt.plot(data[0],data[1],label = label[i])
    # plt.legend()
    # plt.show()

