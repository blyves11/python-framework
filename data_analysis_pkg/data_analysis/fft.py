


import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

directory = r'Z:\alex_yves\Experiments_confidential\_group_project23\Jakub_Kosior_Hemetron_Potentiostat_v3.1_measurements\Trial 43 For Fourrier DC-Coupling\\'
filename = r'C1r-afamplif- ground-550k300000.csv'

data = np.loadtxt(directory + filename, delimiter=',',skiprows=5,max_rows=400000)

# Extract signal and calculate Fourier transform
signal = data[:, 1]
sp = np.fft.fft(signal)

# Calculate sampling frequency
time_values = data[:, 0]
time_interval = np.mean(np.diff(time_values))
sampling_frequency = 1 / time_interval

# Calculate frequency array in Hz
freq = np.fft.fftfreq(signal.size, d=time_interval)
freq_hz = np.fft.fftshift(freq) * sampling_frequency

# Plot
plt.plot(freq_hz, sp.real, label='Real part')
plt.plot(freq_hz, sp.imag, label='Imaginary part')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Amplitude')
plt.legend()
plt.loglog()
plt.grid(True)
plt.show()