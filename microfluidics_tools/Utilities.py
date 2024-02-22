import os
import numpy as np

# Source directory containing folders whose names you want to copy
start_source = r"E:\Data\231115_YC"

# Destination directory where you want to copy the folder names
end_source = r"E:\Data\231121_YC"

def copy_dir(source_directory = start_source, destination_directory= end_source):

    # Ensure the destination directory exists, create it if necessary
    if not os.path.exists(destination_directory):
        os.makedirs(destination_directory)

    # Walk through the source directory and copy its structure
    for root, directories, _ in os.walk(source_directory):
        for directory in directories:
            # directory = directory.replace('_2to', '_4to')
            source_dir = os.path.join(root, directory)
            destination_dir = os.path.join(destination_directory, os.path.relpath(source_dir, source_directory))

            # Create the corresponding directory structure in the destination directory
            os.makedirs(destination_dir, exist_ok=True)

    print("Folder names copied successfully.")

def resistance_rectangle (L, w,h, mu=0.001):
        return 12*mu*L/(w*(h**3)*(1-0.63*(h/w)))
def resistance_circle (R, L, mu=0.001):
    return 8*mu*L/(np.pi*R**4)

def resistance_combination (list_resistances, mode):
    if mode == 'serial':
        return sum(list_resistances)
    if mode == 'parallel':
        inv_list = [1/i for i in list_resistances]
        # print(inv_list)
        return 1/sum(inv_list)


# copy_dir()

# h = 80*10**-6
# Q = 5*10**(-9)/60
# resistance_list = [resistance_rectangle(w=0.002,h=h, L = 0.03),resistance_rectangle(w=0.001,h=h, L = 0.03)]
# parallel_resistance = resistance_combination(resistance_list, mode='parallel')
# print(resistance_list[0]/resistance_list[1])
#
# resistance_list_2 = [parallel_resistance, resistance_rectangle(w=0.002,h=h, L = 0.06), resistance_circle(L= 0.3, R=0.0005)]
# tot_resistance = resistance_combination(resistance_list_2, mode='serial')
# pressure = tot_resistance*Q
#
# resistance_list_s= [resistance_rectangle(w=0.002, h=h, L=0.02), resistance_rectangle(w=0.001, h=h, L = 0.015), resistance_rectangle(w=0.0015, h=h, L = 0.0005), resistance_circle(L= 0.1, R=0.0005)]
# # print(resistance_list_s)
# tot_resistance_s= resistance_combination(resistance_list_s, mode='serial')
# pressure_s = tot_resistance_s*Q
#
# print(f'pressure s in Pa:{pressure_s}, pressure in mbar:{pressure_s*0.01}')
# print(f'pressure y in Pa:{pressure}, pressure in mbar:{pressure*0.01}')
