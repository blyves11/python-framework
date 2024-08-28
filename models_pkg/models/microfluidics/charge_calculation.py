import numpy as np


avgoadro = 6.0221408e23 #1/nmol
rate = 0.434 #ul/min
volume = 1 #min



volume = rate * rate #ul
volume = volume * 1e-6 #l

concentration = 1e-6 #mol/l

atoms = volume * concentration * avgoadro

z = 1
charge = 1.502e-19 #C

charge = z*atoms*charge
print('in solution', charge)

#at 1V/s
width = 0.2
height = 1e-6
charge_peak = width * height/2
print('measured', charge_peak)