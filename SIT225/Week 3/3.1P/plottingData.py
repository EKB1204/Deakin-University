import pandas as pd
import matplotlib.pyplot as plt

# Load your CSV file
df = pd.read_csv('/Users/kelvin/Documents/Deakin University/T2 2025/SIT225 - Data Capture Tech/Week 3/3.1P/cleanedData.csv')

# Convert timestamp to datetime (if not already)
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# Set timestamp as the index (for better plotting)
df.set_index('Timestamp', inplace=True)

# Plot separate graphs for each variable
fig, axs = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

axs[0].plot(df.index, df['X'], color='r')
axs[0].set_title('Accelerometer X-axis')
axs[0].set_ylabel('Acceleration (g)')

axs[1].plot(df.index, df['Y'], color='g')
axs[1].set_title('Accelerometer Y-axis')
axs[1].set_ylabel('Acceleration (g)')

axs[2].plot(df.index, df['Z'], color='b')
axs[2].set_title('Accelerometer Z-axis')
axs[2].set_ylabel('Acceleration (g)')
axs[2].set_xlabel('Time')

plt.tight_layout()
plt.show()

# Plot combined graph of all variables
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['accelX'], label='X-axis', color='r')
plt.plot(df.index, df['accelY'], label='Y-axis', color='g')
plt.plot(df.index, df['accelZ'], label='Z-axis', color='b')

plt.title('Combined Accelerometer Data')
plt.xlabel('Time')
plt.ylabel('Acceleration (g)')
plt.legend()
plt.grid(True)
plt.show()


