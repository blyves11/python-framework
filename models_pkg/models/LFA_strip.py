from models.membrane import Membrane
from models.nanoparticles import GoldNanoparticles
from auxilliaries import constants
import numpy as np

class Line():
    def __init__(self,width):
        self.width = width


class LFA_strip():
    def __init__(self,membrane,nanoparticle,line):

        self.membrane = membrane
        self.nanoparticle = nanoparticle
        self.line = line


        #check if advection-diffusion-reaction-equation can be used
        self.check_ARDE()


    def check_ARDE(self):

        self.calc_epsilon()
        self.calc_peclet_number()


        if self.Pe < 1:
            print('Pe < 1 means that ARDE is simple: Diffusion always dominates')

        elif  1 <= self.Pe < 1/self.epsilon:
            print('1 < Pe < $\\varepsilon^-1$ means that ARDE can be used, but convection needs to be included at macros scale ')

        elif  1/self.epsilon <= self.Pe < 1/self.epsilon**2:
            print('$\\varepsilon^-1 < Pe < $\\varepsilon^-2$ means that ARDE can be used but with a complicated clouser problem ')

        elif self.Pe >= 1/self.epsilon**2:
            print('ARDE is not be justified as PE = ', str(self.Pe), ' and epsion^2 = ', str(1/self.epsilon**2))


    def calc_epsilon(self):
        """
        calculates a dimensionless parameter which is iportantat to estimate
        advection-diffusion-reaction-equation can be used
        :return: self.epsilon
        """

        self.epsilon = self.membrane.pore_size / self.line.width
        return self.epsilon

    def calc_peclet_number(self):
        """
        It is defined to be the ratio of the rate of advection of a physical
        quantity by the flow to the rate of diffusion of the same quantity
        driven by an appropriate gradient.

        The characteristic length is the Volume devided by the surface of a system
        which is radius^2/length
        in case of pores this is just the pore size and means if NOT Pe <<1 the advective flow is to fast for
        for the particles to diffuse to the pore walls when flowing though a poor


        :return: peclet_number
        """
        self.Pe = self.line.width * self.membrane.flow_rate / self.nanoparticle.diffusion_coefficient()

        return self.Pe



class Peclet_analysis():
    """
    Calculates the baoundary values where the ARDE is still valid

    """
    def __init__(self,pore_size = 0, diffiusion_coefficient = 0, line_width = 0, flow_rate = 0):

        self.pore_size = pore_size
        self.diffusion_coefficient = diffiusion_coefficient
        self.line_width = line_width
        self.flow_rate = flow_rate

    def calc_diffusion_coefficient(self):
        """calculates the minimum diffusion coefficient required to still use the ADRE system"""


        D = self.flow_rate * self.pore_size**2/self.line_widht

        return D


    def calc_particle_size(self, T = 293.15, viscosity = 1e-3):
        """using the stokes Einstein relation to calculate the maximum particle allowed to combine with ADRE"""



        D = self.flow_rate * self.pore_size**2/self.line_widht

        diameter = 2* constants.k_b * T / (6 * np.pi * viscosity * D)

        return diameter


    def calc_flow_rate(self):
        """calculate the maximum flow rate to combine with ADRE"""


        flow_rate = D * self.line_widht/ self.pore_size**2

        return flow_rate


    def calc_pore_size(self):
        """calculates the maximum pore size to still use the ADRE system"""



        pore_size = np.sqrt(D * self.line_widht/self.flow_rate)

        return pore_size



    def calc_line_width(self):
        """calculates the minimum line widht required to still use the ADRE system"""

        line_widht = self.flow_rate * self.pore_size**2/ self.diffusion_coefficient

        return line_widht



if __name__ == '__main__':
    import matplotlib.pylab as plt
    from auxilliaries.plotting_library import standard_figure_settings
    import matplotlib as mpl
    import LFA_strip as *

    standard_figure_settings()

    m  = Membrane(5e-6, 1e-2, flow_rate = 0.2e-3)
    AuNp = GoldNanoparticles(40e-9)
    line = Line(500e-6)
    LFA = LFA_strip(m, AuNp,line)
    print(LFA.Pe)
    print(1/LFA.epsilon**2)

    flow_rate = np.linspace(0.1e-3,1e-3,100)
    D_protein = 10**-6 * 10**-4 #m^2/s
    D_Au40 = GoldNanoparticles(40e-9).diffusion_coefficient()
    print(D_Au40)
    D_Au80 = GoldNanoparticles(80e-9).diffusion_coefficient()
    print(D_Au80)

    peclet_immuprobe_01 = Peclet_analysis(pore_size = 0.1e-6, diffiusion_coefficient = D_protein, line_width = 0, flow_rate = flow_rate)
    peclet_immuprobe_045 = Peclet_analysis(pore_size = 0.45e-6, diffiusion_coefficient = D_protein, line_width = 0, flow_rate = flow_rate)
    peclet_lfa_Au40 = Peclet_analysis(pore_size = 5e-6, diffiusion_coefficient = D_Au40, line_width = 0, flow_rate = flow_rate)
    peclet_lfa_Au80 = Peclet_analysis(pore_size = 5e-6, diffiusion_coefficient = D_Au80, line_width = 0, flow_rate = flow_rate)


    mpl.rcParams['lines.linestyle'] = '-'
    mpl.rcParams['lines.marker'] = ''
    figure = plt.figure()
    plt.semilogy(flow_rate, peclet_immuprobe_01.calc_line_width(), label = 'immuprobe 0.1 um')
    plt.semilogy(flow_rate, peclet_immuprobe_045.calc_line_width(), label = 'immuprobe 0.45 um')
    plt.semilogy(flow_rate, peclet_lfa_Au40.calc_line_width(), label = 'lfa 40 AU')
    plt.semilogy(flow_rate, peclet_lfa_Au80.calc_line_width(), label = 'lfa 80 AU')
    plt.xlabel('flow rate $\left[ \\frac{\\rm{m}}{\\rm{s}} \\right]$')
    plt.ylabel('reactive length $\left[\\rm{m}\\right]$')
    # plt.legend()
    figure.savefig('Z:\\alex_yves\Analytical Derivations and simulations\Yves Blickenstorfer\YB005 (Diffusion limitations Peclet)\\lfa_vs_immuprobe.png', format = 'png', dpi = 300)
    plt.show()


