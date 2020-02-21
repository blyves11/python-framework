import numpy as np



class Equilibrium_I_system():
    """"
    claculates the equlibrium concentraions of the iodine, iodide triiodide reaction

    the derivation for the functions if given in analytical derivations YB001
    It has also been verified with comsol

    :param c0_I: initial concentration of I-
    :param c0_I2: initial concentration I2
    :param c0_I2: initial concentration I3 (default 0)
    :param K_eq: equilibrium constant (default 1/580)

    """


    def __init__(self, c0_I, c0_I2, c0_I3 = 0, K_eq = 1/580):



        self.c0_I   = c0_I
        self.c0_I2  = c0_I2
        self.c0_I3  = c0_I3

        self.K_eq = K_eq

        x = self.reaction_x()

        self.cI     = c0_I  - x
        self.cI2    = c0_I2 - x
        self.cI3    = c0_I3 + x


    def reaction_x(self):
        """"helper funtion"""

        if self.c0_I == 0 or self.c0_I2 == 0:
            direction = -1

        elif self.K_eq > (self.c0_I3)/(self.c0_I * self.c0_I2):
            direction = -1

        else:
            direction = 1

        return (self.K_eq * self.c0_I + self.K_eq * self.c0_I2 + 1
                + direction * np.sqrt((self.K_eq * self.c0_I + self.K_eq* self.c0_I2 + 1)**2
                          - 4* self.K_eq * (self.K_eq *self.c0_I*self.c0_I2 - self.c0_I3))) \
                /(2 * self.K_eq)


def test_Equillibrium():
    from models.chemicals import I2, KI

    mass_I2 = 1 *1e-3  #kg
    mass_KI = 4 *1e-3 #kg

    Volume = 40 * 1e-3 #liters

    I2 = I2()
    KI = KI()

    c0_I2 = mass_I2 / I2.M_w / Volume
    c0_I = c0_I2
    c0_I = mass_KI / KI.M_w / Volume


    eq = Equilibrium_I_system(c0_I, c0_I2)


    print('c0_I', eq.c0_I)
    print('c0_I2', eq.c0_I2)
    print('c0_I3', eq.c0_I3)


    print('[I]',  eq.cI)
    print('[I2]', eq.cI2)
    print('[I3]', eq.cI3)


    assert eq.cI == 0.6021952613510501
    assert eq.cI2 == 0.1967942518473976
    assert eq.cI3 == 0.00020432511368184691

    print('sucsessful test')


if __name__ == '__main__':
    test_Equillibrium()
