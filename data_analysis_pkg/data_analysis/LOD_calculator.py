from statistics import NormalDist
from scipy.optimize import minimize





class Limit_of_Detection():

    def __init__(self,baseline, baseline_noise, coefficient_of_variation):
        self.baseline = baseline
        self.baseline_noise = baseline_noise
        self.coefficient_of_variation = coefficient_of_variation

    def minimize_function(self,measurement_current):
        # baseline_distribution = NormalDist(mu = self.baseline, sigma=self.baseline_noise)
        # measurement_distribution = NormalDist(self.baseline + measurement_current, sigma=(self.baseline + measurement_current)*self.coefficient_of_variation)
        # return abs(0.0027 - baseline_distribution.overlap(measurement_distribution))
        pass

    def list_generator(self):
        pass


    def LOD_current(self):
        return minimize(self.minimize_function, x0 = self.baseline + 3*self.baseline_noise)

if __name__ == '__main__':
    # LOD = Limit_of_Detection(0,0.1,0.25)
    # print(LOD.LOD_current())

    ND = NormalDist(0,1)
    print((1-ND.cdf(3))*100)
