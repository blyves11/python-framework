import numpy as np
import matplotlib.pyplot as plt


def initialize_concentration(grid_size, L):
    dx = L / grid_size
    grid = np.zeros(grid_size)
    mid_point = int(grid_size / 3)
    grid[:mid_point] = 0.5
    return grid

def diffuse(concentration, diffusion_coefficient, dt, dx):
    new_concentration = np.zeros_like(concentration)

    # Update concentration at x = 0
    new_concentration[0] = concentration[0] + diffusion_coefficient * dt * ((concentration[1] - concentration[0]) / dx**2)
    # Update concentration at x = L
    new_concentration[-1] = concentration[-1] + diffusion_coefficient * dt * ((concentration[-2] -concentration[-1]) / dx**2)

    for i in range(1, len(concentration)-1):
        new_concentration[i] = concentration[i] + diffusion_coefficient * dt * (concentration[i-1] - 2 * concentration[i] + concentration[i+1]) / dx**2

    return new_concentration

def plot_concentration(concentration, L):
    plt.figure(figsize=(10, 5))
    plt.plot(np.linspace(0, L, len(concentration)), concentration, 'b-')
    plt.title('Protein Diffusion Simulation')
    plt.xlabel('Position (mm)')
    plt.ylabel('Concentration')
    plt.axvline(x=L*2/3, color='red')
    plt.ylim(0, 1)
    plt.show()

def simulate_diffusion(grid_size, L, diffusion_coefficient, dt, num_steps):
    dx = L / grid_size
    concentration = initialize_concentration(grid_size, L)
    #print(concentration)
    plot_concentration(concentration, L)
    for step in range(num_steps):
        concentration = diffuse(concentration, diffusion_coefficient, dt, dx)

        # if step %1000 == 0:
        #      print(concentration)
        #      plot_concentration(concentration, L)


    plot_concentration(concentration, L)

# Simulation parameters
grid_size = 900
L = 6e-3  # Length of the domain in mm

#diffusion coefficients:https://www.sciencedirect.com/science/article/pii/S0006349507712444
#BSA = 7e-11, trito seems to be similar
#iodie = 1e-9


diffusion_coefficient = 1e-9# m2/s. Standard diffusion coefficient of the protein
dt = 0.01  # s Time step

num_steps = 600*100
print('total time [s]: ', dt*num_steps)
# Run the simulation
simulate_diffusion(grid_size, L, diffusion_coefficient, dt, num_steps)
