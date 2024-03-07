import os
import pandas as pd
import matplotlib.pyplot as plt

def calculate_difference_from_average(directory, filename):
    # Read the TXT file into a pandas DataFrame, skipping the first line
    df = pd.read_csv(os.path.join(directory, filename), header=None, delimiter='\t', skiprows=1)
    window = 15
    # Calculate rolling deviation with a window of 3 (adjust window size as needed)
    rolling_average = df.iloc[:, 2].rolling(window=window*2, min_periods=1).mean()
    deviation = df.iloc[:-window, 2] - rolling_average[window:]

    # Define the time range for calculating average deviation
    start_time = 1000
    end_time = 120000

#
    # Plot the signal
    plt.figure(figsize=(10, 6))

    xlim = [5000,100000]

    plt.subplot(2, 1, 1)  # Subplot for the original signal
    plt.plot(df.iloc[:, 0], df.iloc[:, 2], color='blue', label='Noisy Signal')
    plt.plot(df.iloc[:-window, 0], rolling_average[window:], color='red', label='average')
    plt.xlabel('Time')
    plt.ylabel('Value')
    plt.xlim(xlim)
    plt.ylim([-4800,-6000])
    plt.title('Noisy Signal')
    plt.legend()

    # Plot the rolling deviation on a new graph
    plt.subplot(2, 1, 2)  # Subplot for the rolling deviation
    plt.plot(df.iloc[:, 0], deviation, color='red', label='Rolling Deviation')
    plt.xlabel('Time')
    plt.ylabel('Deviation')
    plt.title('Rolling Deviation of Noisy Signal')
    plt.legend()


    # Calculate and display the average rolling deviation within the specified time range
    average_deviation = deviation.mean()
    plt.text(0.5, 0.5, f"Average Deviation (Time range {start_time}-{end_time}): {average_deviation:.2f}", fontsize=12, transform=plt.gca().transAxes)


    # Show the plot
    plt.tight_layout()
    plt.show()

def plot_noisy_signal(directory, filename):
    # Read the TXT file into a pandas DataFrame, skipping the first line
    df = pd.read_csv(os.path.join(directory, filename), header=None, delimiter='\t', skiprows=1)

    # Calculate rolling deviation with a window of 3 (adjust window size as needed)
    rolling_deviation = df.iloc[:, 2].rolling(window=3, min_periods=1).std()

    # Define the time range for calculating average deviation
    start_time = 1000
    end_time = 120000

    # Filter the rolling deviation values within the specified time range
    deviation_within_range = rolling_deviation[(df.iloc[:, 0] >= start_time) & (df.iloc[:, 0] <= end_time)]

    # Plot the signal
    plt.figure(figsize=(10, 6))

    plt.subplot(2, 1, 1)  # Subplot for the original signal
    plt.plot(df.iloc[:, 0], df.iloc[:, 2], color='blue', label='Noisy Signal')
    plt.xlabel('Time')
    plt.ylabel('Value')
    plt.title('Noisy Signal')
    plt.legend()

    # Plot the rolling deviation on a new graph
    plt.subplot(2, 1, 2)  # Subplot for the rolling deviation
    plt.plot(df.iloc[:, 0], rolling_deviation, color='red', label='Rolling Deviation')
    plt.xlabel('Time')
    plt.ylabel('Deviation')
    plt.title('Rolling Deviation of Noisy Signal')
    plt.legend()


    # Calculate and display the average rolling deviation within the specified time range
    average_deviation = deviation_within_range.mean()
    plt.text(0.5, 0.5, f"Average Deviation (Time range {start_time}-{end_time}): {average_deviation:.2f}", fontsize=12, transform=plt.gca().transAxes)


    # Show the plot
    plt.tight_layout()
    plt.show()


# User input: directory and filename
directory = (r'Z:\alex_yves\Experiments_confidential\_group_project23\Jakub_Kosior_Hemetron_Potentiostat_v3.1_measurements\Trial 53')  # Replace with the directory where the file is located
filename = 'CSV.txt'  # Replace with the filename

# Call the function to plot the noisy signal
calculate_difference_from_average(directory, filename)
# plot_noisy_signal(directory, filename)
