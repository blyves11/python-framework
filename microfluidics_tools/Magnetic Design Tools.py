import numpy as np
import pandas as pd
from scipy.stats import norm, lognorm
import matplotlib.pyplot as plt
import plotting_library_microfluidics as pl

pl.figure_settings_documentation()

def langevin_function(x):
    # Avoid division by zero for very small x
    return np.where(np.abs(x) < 1e-10, x/3, (1/np.tanh(x)) - (1/x))
def permeability(list_percentage):
    list_permeability=[]
    for percentage in list_percentage:
        list_permeability.append((norm.ppf(percentage)*0.1)+1.2)
    return list_permeability

# print(permeability(np.linspace(0.05,0.95,11)))
mu = 59
std = 25
bins =150

def discrete_histogram(avg, sigma, bin = bins):
    right_lim = 3*avg
    left_lim = 2*avg-right_lim
    #  Define the range and number of bins

    bin_edges = np.linspace(left_lim, right_lim, bin)  # 30 bins between 0.8 and 1.6
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

    # Number of samples (choose a large number for approximation)
    n_samples = 1000

    # Calculate the area (probability) for each bin
    probabilities = norm.cdf(bin_edges[1:], loc=avg, scale=sigma) - norm.cdf(bin_edges[:-1], loc=avg, scale=sigma)

    # Calculate the frequency for each bin
    frequencies = probabilities * n_samples

    x = np.linspace(left_lim, right_lim,10000)
    plt.plot(x, norm.pdf(x,loc=avg, scale=sigma)* n_samples * np.diff(bin_edges)[0],'black', markersize= 0.1)

    # Plot the bar chart (histogram-like)
    plt.bar(bin_centers, frequencies, width=np.diff(bin_edges), edgecolor='black', align='center', alpha=1, color='#CD5C5C')
    frequencies_int = [int(item) for item in frequencies]
    print( [int(item) for item in frequencies], bin_centers )
    tuples_filtered = [(freq, round(bin_center,2)) for freq, bin_center in zip(frequencies_int, bin_centers) if freq > 1]
    sum_frequencies_filtered = sum(freq for freq, _ in tuples_filtered)

    print("Filtered Tuples:", tuples_filtered)
    print("Sum of samples after Filtering:", sum_frequencies_filtered)


    # Sample data from the same normal distribution
    # sample_data = np.random.normal(loc=1.2, scale=0.1, size=1000)

    # Plot histogram of the sample data
    # plt.hist(sample_data, bins=30, density=True, alpha=0.6, color='g')

    # plt.xlim([left_lim+0.2,right_lim-0.2]
    plt.xlim([0,2*avg])
    plt.xlabel('$M_S$ [emu/g]')
    plt.ylabel('Number of particles')
    plt.title('Assumed Magnetization Distribution')
    # plt.savefig('Magnetization Distribution.png')


def discrete_log_histogram(avg, sigma, bins=30):
    # Convert average and sigma to the scale of the log-normal distribution
    mu = np.log(avg ** 2 / np.sqrt(avg ** 2 + sigma ** 2))
    sigma = np.sqrt(np.log(1 + (sigma ** 2 / avg ** 2)))
    print(mu, sigma)

    # mu = avg

    # Define the range and number of bins in log-space
    right_lim = np.exp(mu + 4 * sigma)
    left_lim = np.exp(mu - 4 * sigma)
    bin_edges = np.linspace(left_lim, right_lim, bins)
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

    # Number of samples
    n_samples = 1000

    # Calculate the area (probability) for each bin in log-space
    probabilities = lognorm.cdf(bin_edges[1:], s=sigma, scale=np.exp(mu)) - lognorm.cdf(bin_edges[:-1], s=sigma,
                                                                                        scale=np.exp(mu))
    frequencies = probabilities * n_samples

    # Plot the probability density function
    x = np.linspace(left_lim, right_lim, 10000)
    plt.plot(x, lognorm.pdf(x, s=sigma, scale=np.exp(mu)) * n_samples * np.diff(bin_edges)[0], 'black', markersize=0.1)

    # Plot the bar chart (histogram-like)
    plt.bar(bin_centers, frequencies, width=np.diff(bin_edges), edgecolor='black', align='center', alpha=0.95)

    # Additional print statements and filtering (same as in your original code)
    frequencies_int = [int(item) for item in frequencies]
    # print(frequencies_int, bin_centers)
    tuples_filtered = [(freq, round(bin_center, 0)) for freq, bin_center in zip(frequencies_int, bin_centers) if
                       freq > 1]
    sum_frequencies_filtered = sum(freq for freq, _ in tuples_filtered)

    print("Filtered Tuples:", tuples_filtered)
    print("Sum of samples after Filtering:", sum_frequencies_filtered)

    plt.xlim([avg-200, avg+500])
    plt.xlabel('$M_S$ $[emu/cm^3]$')
    plt.ylabel('Number of particles')
    plt.title('Assumed Log-normal Magnetization Distribution')
    plt.savefig('lognorm_dist.png')
    # plt.show()


# discrete_histogram(avg=1.18, sigma=0.1)

# discrete_log_histogram(avg=59, sigma=40, bins=55)

def M_V(path =r'F:\MA\VSM' , file_name = '30ul_40%_hotglue_in_eppi_+-1.5T_003 Step 1 Hysteresis Measurement.csv',scaled = True,  langevin = False):
    df = pd.read_csv(f'{path}\\{file_name}', skiprows=47, encoding='utf-8')
    x_values = np.linspace(-15000, 15000, 1000)
    y_values = langevin_function(x_values/320)*35*1700

    N_A = 6.022e23
    con_particles = 18.65e-9   #molar/m^3
    n_particles = con_particles *N_A * 30 * 1e-9
    volume_sphere = 4/3*np.pi*(0.5e-6)**3
    # M_V = 4.15e-6/(4/10*volume_sphere*n_particles)
    if scaled:
        df['Moment (m) [emu]']= df['Moment (m) [emu]'].divide((4/10*volume_sphere*n_particles*1000))

    plt.plot(df['Field [Oe]'], df['Moment (m) [emu]'], label = 'VSM Measurement', lw = 0.5, markersize = 3)
    if langevin:
        plt.plot(x_values, y_values, label='Langevin Function', linestyle = 'dashed', lw = 0.5, markersize = 3)



    if scaled:
        plt.ylabel('M [A/m]')
    else:
        plt.ylabel('m [emu]')

    plt.xlabel('H [Oe]')
    plt.legend()

    plt.savefig('Magnetization.png')
    # plt.title('Magnetization Curve 40% Magnetite')

    return M_V
M_V(scaled = True, langevin=True)



# Create an array of values (e.g., magnetic field strength * magnetic moment)
# x_values = np.linspace(-50, 50, 1000)
#
# # Calculate the Langevin function for each value
# # y_values = langevin_function(x_values)*43
# y_values = langevin_function(x_values)*34.9
# # y2 = np.tanh(x_values/9)*42.8
# # Plotting the Langevin function
# plt.plot(x_values*320, y_values, label='Langevin Function')
# # plt.plot(x_values*300, y2)
# plt.title('Langevin Function')
# plt.xlabel('H [Oe]')
# plt.ylabel('M [emu/g]')
# plt.grid(True)
# plt.legend()
# plt.ylim(-45,45)
plt.show()

