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

        self.calc_flow_rate()
        self.check_ARDE()

    def check_ARDE(self):

        self.calc_epsilon()
        self.calc_peclet_number()

        if self.Pe < 1:
            print('Pe < 1 means that ARDE is simple: Diffusion always dominates')

        elif 1 <= self.Pe < 1 / self.epsilon:
            print(
                '1 < Pe < $\\varepsilon^-1$ means that ARDE can be used, but convection needs to be included at macros scale ')

        elif 1 / self.epsilon <= self.Pe < 1 / self.epsilon ** 2:
            print(
                '$\\varepsilon^-1 < Pe < $\\varepsilon^-2$ means that ARDE can be used but with a complicated clouser problem ')

        elif self.Pe >= 1 / self.epsilon ** 2:
            print('ADRE is not justified as PE = ', str(self.Pe), ' and epsilon^2 = ', str(1 / self.epsilon ** 2))

    def calc_epsilon(self):
        self.epsilon = self.membrane.pore_size / self.line.width
        return self.epsilon


    def calc_peclet_number(self):

        self.Pe = self.line.width * (self.flowrate/10**3)/ self.nanoparticle.diffusion_coefficient()

        return self.Pe

    def calc_flow_rate(self, volume=90,width=5,thickness=0.12, time=10*60):

        self.flowrate = volume/(width*thickness*time)

        return self.flowrate

if __name__ == '__main__':

    m = Membrane(8e-6, 0.3e-3, flow_rate=0.3e-3)
    AuNp = GoldNanoparticles(100e-9)
    line = Line(10e-3)

    LFA = LFA_strip(m, AuNp, line)
    print("Peclet No.=",LFA.Pe)
    print("1/epsilon^2 =", 1/LFA.epsilon**2)
    print("Ratio =", LFA.Pe/(1/LFA.epsilon**2))
    print("Flowrate (mm/s) =", LFA.flowrate)
    D_protein = 10**-6 * 10**-4 #m^2/s
    D_Au40 = GoldNanoparticles(40e-9).diffusion_coefficient()
    print("Diff. Coeff. 40nm=", D_Au40)
    D_Au100 = GoldNanoparticles(100e-9).diffusion_coefficient()
    print("Diff. Coeff. 100nm=", D_Au100)







