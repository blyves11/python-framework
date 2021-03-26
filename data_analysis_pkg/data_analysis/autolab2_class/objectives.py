import numpy as np

# ==================================== =========================================
# Fit Objectives
# =============================================================================

sqrt_2pi = np.sqrt(2*np.pi)
def objective(x, a, b, c, d, e, omega, mu):
    """helper function for the function find charge"""
    return (a * np.exp(b * x)) + c * x + d + \
           (e / omega / sqrt_2pi) * np.exp(-((x - mu) / omega) ** 2 / 2)


def gauss(x, e, omega, mu):
    """helper function for the function find charge"""
    return (e / omega / sqrt_2pi) * np.exp(-((x - mu) / omega) ** 2 / 2)

def exp_only(x, a, b, c):
    """helper function with exponential only"""
    return (a * np.exp(b * x)) + c

def objective_no_gauss(x, a, b, c, d):
    """helper function for the function find charge"""
    return (a * np.exp(b * x)) + c * x + d



def f1(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """linear"""
    return (a + b*x)

def f2(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """gaussian"""
    return (e / sigma / sqrt_2pi) * np.exp(-((x - mu) / sigma) ** 2 / 2)

def f3(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """exponential"""
    return (c * np.exp(d * x))

def f3_a(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """exponential"""
    return a + (c * np.exp(d * x))

def f123(x, a=None, b=None, c=None, d=None, e=None, sigma=None, mu=None):
    """total fit function"""
    return f1(x, a, b, c, d, e, sigma, mu ) + f2(x, a, b, c, d, e, sigma, mu) + f3(x, a, b, c, d, e, sigma, mu)

def f12(x, a=None, b=None,c = None, d= None, e=None, sigma=None ,mu=None):
    return (a + b*x) + (e / sigma / sqrt_2pi) * np.exp(-((x - mu) / sigma) ** 2 / 2)


def f23(x, a = None, b = None, c=None, d=None, e=None, sigma=None, mu=None):
    return a + (c * np.exp(d * x))  + (e / sigma / sqrt_2pi) * np.exp(-((x - mu) / sigma) ** 2 / 2)
