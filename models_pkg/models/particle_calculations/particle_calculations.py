import pandas as pd
import math
import scipy.constants as const


def cross_section(diameter):
    res = (diameter / 2) ** 2 * math.pi
    return res


def surface(diameter):
    res = 4 * cross_section(diameter)
    return res


def volume(diameter):
    res = (diameter / 2) ** 3 * 4 / 3 * math.pi
    return res


class Particle_Calculations():

    def __init__(self):
        """
        sets up empty pandas dataframes for the gold and magnetic particles
        """
        # self.columnsAu = ['diameter', 'density', 'concentration']
        # self.dataFrameAu = pd.DataFrame(columns=self.columnsAu)
        # self.columnsMP = ['diameter', 'density', 'concentration']
        # self.dataFrameMP = pd.DataFrame(columns=self.columnsMP)
        self.dataFrameOverview = pd.read_csv('AuNP_table.csv', delimiter=';')
        print('Possible Gold Diameters:')
        print(self.dataFrameOverview)

    def add_AuNP(self, diameter, OD):
        """
        Add data for the gold nanoparticles (AuNPs) used for the assay in question to the AuNP dataframe.
        @param diameter: diameter of the AuNPs (in nm)
        @param OD: optical density of the AuNPs (in OD)
        """
        if not isinstance(diameter, int):
            raise TypeError('diameter must be an integer')
        elif diameter in self.dataFrameOverview.values:
            self.gold_diameter = diameter
        else:
            raise ValueError('diameter must be an existing particle diameter')

        self.gold_OD = OD

    def add_MP(self, diameter=1e-6, density=1.7e9, mass_concentration=10):
        """
        Add magnetic particle data.
        @param diameter: in m
        @param density: in mg/m^3
        @param mass_concentration: in mg/ml
        """
        self.dataFrameMP = pd.DataFrame(
            {
                "diameter": diameter,
                "density": density,
                "mass_concentration": mass_concentration,
            },
            index=[0]
        )

    def gold_concentration(self):
        """
        @return: the gold nanoparticle concentration (in M)
        """
        row = self.dataFrameOverview.loc[self.dataFrameOverview['diameter'] == self.gold_diameter]
        mol_conc = row.iloc[0]['molar_conc']
        return mol_conc * self.gold_OD

    def gold_conc_to_OD(self, concentration):
        """
        @param concentration: concentration which should be converted to OD
        @return: the optical density of gold particles with a specific concentration (and pre-specified diameter)
        """
        row = self.dataFrameOverview.loc[self.dataFrameOverview['diameter'] == self.gold_diameter]
        mol_conc = row.iloc[0]['molar_conc']
        return concentration / mol_conc

    def gold_number_of_particles(self):
        """
        @return: the number of gold nanoparticles per ml
        """
        res = self.gold_concentration() * 1e-3 * const.Avogadro
        return res

    def gold_mass(self):
        """
        @return: the weight of the gold nanoparticles in g/ml
        """
        row = self.dataFrameOverview.loc[self.dataFrameOverview['diameter'] == self.gold_diameter]
        part_mass = row.iloc[0]['particle_mass']
        return self.gold_number_of_particles() * part_mass

    def gold_amount_exp(self, available_OD, target_volume):
        """
        find out how much of the available AuNPs has to be added to the target volume to get the desired OD
        @param available_OD: OD of the available AuNPs
        @param target_volume: volume of solution that should be prepared
        @return: volume of available AuNPs that needs to be added to get the desired OD
        """
        res = target_volume / available_OD * self.gold_OD
        return res

    def MP_number_of_particles(self):
        """
        @return: the number of magnetic particles per ml
        """
        particle_volume = volume(self.dataFrameMP.loc[0]["diameter"])
        particle_weight = particle_volume * self.dataFrameMP.loc[0]["density"]
        number_of_particles = self.dataFrameMP.loc[0]["mass_concentration"] / particle_weight
        return number_of_particles

    def MP_concentration(self):
        """
        @return: the concentration of the magnetic particles
        """
        number_of_particles = self.MP_number_of_particles()
        conc = number_of_particles / const.Avogadro * 1e3
        return conc

    def AuNP_cover_MP(self):
        """
        @return: the number of AuNPs which are needed to completely cover a magnetic particle
        """
        AuNP_cs = cross_section(self.gold_diameter * 1e-9)
        MP_surface = surface(self.dataFrameMP.loc[0]["diameter"])
        AuNP_per_MP = MP_surface / AuNP_cs
        return AuNP_per_MP

    def AuNP_cover_MP_conc(self):
        """
        @return: the concentration of AuNPs needed to completely cover all MPs
        """
        AuNP_per_MP = self.AuNP_cover_MP()
        MP_conc = self.MP_concentration()
        Au_conc = MP_conc * AuNP_per_MP
        return Au_conc

    def cover_MP(self, area):
        """
        How many particles with a certain cross sectional area are needed to cover a magnetic particle?
        @param area: cross sectional area of the particle/desired area per particle
        @return: number of particles needed to cover a magnetic particle
        """
        area = area * 1e-18
        MP_surface = surface(self.dataFrameMP.loc[0]["diameter"])
        cov = MP_surface / area
        return cov

    def cover_MP_conc(self, area):
        """
        @param area: cross sectional area of the particle/desired area per particle
        @return: the concentration of the particles in question needed to completely cover all MPs
        """
        cov = self.cover_MP(area)
        MP_conc = self.MP_concentration()
        p_conc = MP_conc * cov
        return p_conc



diameter = 50
area_particle = surface(diameter)
print(area_particle)
BSA_area = 5*5

OD = 10* 5.53/505.5

p = Particle_Calculations()
p.add_AuNP(diameter, OD)

BSA_per_particle = area_particle/BSA_area
print(p.gold_concentration())
BSA_concentration = BSA_per_particle * p.gold_concentration()


print(BSA_per_particle)
print(BSA_concentration)