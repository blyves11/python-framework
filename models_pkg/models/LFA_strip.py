from models.membrane import Membrane
from models.nanoparticles import GoldNanoparticles

class LFA_strip():
    def __init__(self,membrane,nanoparticle):

        self.membrane = membrane
        self.nanoparticle = nanoparticle


        #check if advection-diffusion-reaction-equation can be used
        self.check_ARDE()


    def check_ARDE(self):

        self.calc_epsilon()
        self.calc_peclet_number()

        if self.Pe * 2 > 1/self.epsilon**2:
            print('ARDE might not be justified as PE = ', str(self.Pe), ' and epsion^2 = ', str(self.epsilon**2))


    def calc_epsilon(self):
        """
        calculates a dimensionless parameter which is iportantat to estimate
        advection-diffusion-reaction-equation can be used
        :return: self.epsilon
        """

        self.epsilon = self.membrane.pore_size / self.membrane.length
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
        self.Pe = self.membrane.pore_size * self.membrane.flow_rate / self.nanoparticle.diffusion_coefficient()

        return self.Pe



if __name__ == '__main__':
        m  = Membrane(20e-6, 1e-2, flow_rate = 0.2e-3)
        AuNp = GoldNanoparticles(400e-9)
        LFA = LFA_strip(m, AuNp)
        print(LFA.Pe)
        print(LFA.epsilon)
        print(2e4**(-1/2.5))
