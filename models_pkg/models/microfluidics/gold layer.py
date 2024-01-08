import numpy

film_height = 1e-9 #m
ele_size = (1e-3)**2 #m^2
density = 19.32 *10**6 #g/m^3
molar_weight = 196.99 #g/mol

channel_height = 80e-6
channel_width = 2e-3
dissolution_length = 100e-3
Vol = (channel_height * channel_width*dissolution_length)  * 10**-3

amount = film_height*ele_size*density/molar_weight

print(amount)

con_dis =  5e-6

amount_dis = con_dis* 10e-6

print(amount_dis)