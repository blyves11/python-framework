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


class GoldNanoparticles(Nanoparticles):
    def __init__(self,diameter):
        super().__init__(diameter)

    def material_properties(self):
        """always SI units"""

        self.density = 19.3 * 1e-3 / (1e-2)**3 #kg/m^3
        self.molar_weight = 196.96657 * 1e-3 #kg/mol


if __name__ == '__main__':
    AuNp = GoldNanoparticles(16e-9)
    print(AuNp.concentration_particles_from_atom_weight_conc(46e-6))
    print(12.5/2**8)






