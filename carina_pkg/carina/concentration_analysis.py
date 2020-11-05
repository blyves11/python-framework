from sympy.solvers import solve
from sympy import Symbol

def gold_concentration(cI, cI3):
    """
        :param cI: concentration of iodide I- (in M)
        :param cI3: concentration of triiodide I3- (in M)
    """
    cAu0 = 2.96e-4 # [mM]
    K = 27.85
    #K = 3000
    x = Symbol('x') # x corresponds do cAuI2/cAu_aq
    res = solve(K*cI*cI3*(cAu0-x)**2-x**2, x)
    print(res)


if __name__ == '__main__':
    gold_concentration(10e-3,10e-3)