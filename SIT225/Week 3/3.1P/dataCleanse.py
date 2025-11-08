import pandas as pd
import re

# Data cleansing script for accelerometer data from a CSV file
df = pd.read_csv('/Users/kelvin/Documents/Deakin University/T2 2025/SIT225 - Data Capture Tech/Week 3/3.1P/serial_monitor_export.csv')

# Ensure the 'Timestamp' column is in datetime format
def extract_xyz(value):
    pattern = r"X:\s*([-+]?\d*\.\d+|\d+)\s*\\tY:\s*([-+]?\d*\.\d+|\d+)\s*\\tZ:\s*([-+]?\d*\.\d+|\d+)" # Regular expression to match X, Y, Z values
    match = re.search(pattern, value) # Match the pattern in the 'Value' column
    
    # If a match is found, extract the values
    if match:
        return float(match.group(1)), float(match.group(2)), float(match.group(3)) # Return as a tuple
    else:
        return None

# Apply the extraction function to the 'Value' column
xyz_values = df['Value'].apply(extract_xyz)

# Filter out rows where the extraction failed (i.e., returned None)
filtered_df = df[xyz_values.notnull()].copy()

# Create new columns for X, Y, Z values
filtered_df[['X', 'Y', 'Z']] = pd.DataFrame(xyz_values[xyz_values.notnull()].tolist(), index=filtered_df.index)

# Convert 'Timestamp' to datetime format
filtered_df = filtered_df[['Timestamp', 'X', 'Y', 'Z']]

# Save the cleaned data to a new CSV file
filtered_df.to_csv('/Users/kelvin/Documents/Deakin University/T2 2025/SIT225 - Data Capture Tech/Week 3/3.1P/cleanedData.csv', index=False)

print("Cleaning complete")
