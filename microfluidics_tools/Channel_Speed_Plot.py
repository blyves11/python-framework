import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel('C:\Python_Data\Channel_Speed_Data.xlsx')

fig, ax = plt.subplots()

#data.plot(x='Distance', y='#1', ax=ax)
data.plot(x='Distance', y='#2', ax=ax, label='Sample 2')
data.plot(x='Distance', y='#3', ax=ax, label='Sample 3')
#data.plot(x='Distance', y='#4', ax=ax, label='Sample 4')
#data.plot(x='Distance', y='#5', ax=ax)

# Calculate average values
data['Average'] = data[['#2', '#3']].mean(axis=1)

# Plot the average curve
data.plot(x='Distance', y='Average', ax=ax, color='black', linewidth=2, label='Average')

plt.title('Channel Speed Plot')
plt.xlabel('Distance [mm]')
plt.ylabel('Time [s]')
plt.legend()

plt.show()