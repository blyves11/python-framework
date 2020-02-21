


class Chemical_Species():
    def __init__(self):
        self.set_M_w()

    def set_M_w(self):
        """Molecular weight in kg/mol"""
        pass

class KI(Chemical_Species):
    def __init__(self):
        super().__init__()

    def set_M_w(self):
        self.M_w = 166.00277 *1e-3


class I_m(Chemical_Species):
    def __init__(self):
        super().__init__()


    def set_M_w(self):
        self.M_w = 	126.90447 *1e-3

class I2(Chemical_Species):
    def __init__(self):
        super().__init__()


    def set_M_w(self):
        self.M_w = 126.90447 *1e-3

class I3_m(Chemical_Species):
    def __init__(self):
        super().__init__()


    def set_M_w(self):
        self.M_w = 	380.71341 *1e-3