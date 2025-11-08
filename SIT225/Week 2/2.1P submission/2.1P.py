import serial
import csv
import time
from datetime import datetime, timedelta

PORT = '/dev/tty.usbmodem1101'  
BAUD_RATE = 9600
CSV_FILENAME = 'submission_test_data.csv'  

ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
time.sleep(2)  

print("Logging started")

# Set the end time of my program for 30 minutes from now
end_time = datetime.now() + timedelta(minutes=30) 

try:
    while datetime.now() < end_time:
        line = ser.readline().decode().strip() # Read a line from the serial port
        if line and ',' in line: # Check if the line contains data, and is formatted correctly
            temp, hum = line.split(',') # Split the line into temperature and humidity
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S') # Get the current timestamp
            with open(CSV_FILENAME, 'a', newline='') as file: # Open the CSV file in append mode    
                writer = csv.writer(file) # Create a CSV writer object
                writer.writerow([timestamp, temp, hum]) # Write the timestamp, temperature, and humidity to the CSV file
            print(f"{timestamp},{temp},{hum}") # Print the data to the console
    print("\n30 minutes have passed. Logging stopped automatically as per instructed.")
finally:
    ser.close() # Close the serial port
