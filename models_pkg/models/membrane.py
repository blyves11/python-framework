import numpy as np

class Membrane():
    def __init__(self,pore_size, length, flow_rate = ''):

        self.pore_size = pore_size
        self.length = length
        if flow_rate == '':
            self.calculate_flow_rate_washburn()
        else:
            self.set_flow_rate(flow_rate)

    def set_flow_rate(self,flow_rate):
        """set the flow rate manually as the equation is not perfect"""
        self.flow_rate = flow_rate
        return self.flow_rate

    def calculate_flow_rate_washburn(self, time, viscosity = 1e-3, surface_tension = 72.8e-3, contact_angle = 60 * np.pi / 180):
        """calculates the flow rate according to the washburn eqaution
        seems to be not very accurate

        :param time: time after the start
        :param viscosity: dynamic viscosity of the liqui (default 1 mPa * s (water)
        :param surface_tension: surface tension of the liquid (defualt 72.3e-3 N/m (water)
        :param contact_angle: contact angle (default 60 + Co (Hyväluoma, J. et al., 2006. Simulation of liquid penetration in paper. Physical review. E, Statistical, nonlinear, and soft matter physics, 73(3 Pt 2), p.036705.)

        :return flow_rate: flow rate in m/s

        """

        self.flow_rate = np.sqrt(surface_tension * np.cos(contact_angle) * self.pore_size/2 / (2 * viscosity * time))

        return self.flow_rate


if __name__ == '__main__':
    m  = Membrane(10e-6)
    print(m.calculate_flow_rate_washburn(100))
