import numpy as np
import auxilliaries.constants as constants


class Nanoparticles():
    """
    calculates the properties of
    round nanoparticles


    :param diameter = diameter in meter
    """

    def __init__(self, diameter):
        self.material_properties()
        self.diameter = diameter


    def material_properties(self):
        """always SI units"""
        return 'needs to be specified'


    def volume(self):
        return 4/3 * np.pi * (self.diameter/2)**3

    def atoms_per_particle(self):
        return self.atoms_per_particle_molar() * constants.N_A

    def atoms_per_particle_molar(self):
        return self.volume() * self.density / self.molar_weight


    def concentration_particles_from_atom_weight_conc(self,atom_weight_conc):
        return atom_weight_conc /(self.molar_weight * self.atoms_per_particle_molar())


    def diffusion_coefficient(self,T = 293.15, viscosity = 1e-3):
        """according to stokes einstein relation
        :param T: Temperature in K (default = 293.15)
        :param viscosity: dynamic viscosity (default 1 mPa * s (water)

        :returns D_p: diffusio koefitien [m^2/s]

        """
        self.D_p = constants.k_b * T / (6 * np.pi * viscosity * self.diameter/2)
        return self.D_p


class GoldNanoparticles(Nanoparticles):
    def __init__(self,diameter):
        super().__init__(diameter)

    def material_properties(self):
        """always SI units"""

        self.density = 19.3 * 1e-3 / (1e-2)**3 #kg/m^3
        self.molar_weight = 196.96657 * 1e-3 #kg/mol


if __name__ == '__main__':
    AuNp = GoldNanoparticles(40e-9)

    surface_area = 4*np.pi*(20e-9)**2
    area_enzyme = 5e-9*5e-9
    number_enzyme = surface_area /area_enzyme
    print(AuNp.atoms_per_particle())
    print(AuNp.volume())
    print(number_enzyme)
    print(AuNp.atoms_per_particle()/number_enzyme)
    print(AuNp.concentration_particles_from_atom_weight_conc(46e-6))
    print(12.5/2**8)







