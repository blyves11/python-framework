from sympy.solvers import solve
from sympy import Symbol
import math

def gold_concentration(cI, cI3):
    """
        :param cI: concentration of iodide I- (in M)
        :param cI3: concentration of triiodide I3- (in M)
    """
    cAu0 = 2.96e-4 # [M]
    cAu0 = 1
    #K = 27.85
    #K = 3000
    K = 0.036
    x = Symbol('x') # x corresponds do cAuI2/cAu_aq
    res = solve(K*cI*cI3*(cAu0-x)**2-x**2, x)
    res = solve(K * cI * cI3 - x**2, x)
    print(res)

def gold_dissolution(cI, cI3):
    """
        :param cI: concentration of iodide I- (in M)
        :param cI3: concentration of triiodide I3- (in M)
    """
    K = 0.036
    x = Symbol('x')  # x corresponds do cAuI2/cAu_aq
    res = solve(K*cI*cI3 - K/2*x*(cI+cI3) + (K/4-1)*(x**2), x)
    print(res)
    res2 = K/2 * (cI+cI3) - math.sqrt(K**2 / 4 * (cI+cI3)**2 - 4 * (K/4 -1)* K * cI*cI3) / (2*(K/4-1))
    print(res2)


if __name__ == '__main__':
    gold_dissolution(491e-3,152e-3)