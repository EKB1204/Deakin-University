import sys
import traceback
from arduino_iot_cloud import ArduinoCloudClient
from datetime import datetime

DEVICE_ID = "10c19795-bfed-4afd-bff1-ce788201b0a4"
SECRET_KEY = "Up@lbNsX1WcHk#xNJpK8PjHae"

# Open the file globally before callback
log_file = open("/Users/kelvin/Documents/Deakin University/T2 2025/SIT225 - Data Capture Tech/Week 3/temperature_data.csv", mode="a")

# Create a header if file is empty, this helps keeps the file format consistent
if log_file.tell() == 0:
    log_file.write("Timestamp,Temperature\n")

# Callback function to handle temperature changes
def on_temperature_changed(client, value):
    timestamp = datetime.now().strftime("%H:%M:%S") # Get current time
    csv_line = f"{timestamp},{value}\n" # Format the data as CSV
    log_file.write(csv_line) # Write the data to file
    log_file.flush()  # Push data immediately to disk
    print(f"Logged: {csv_line.strip()}")

def main():
    print("main() function") # Debugging line to confirm we are in the main function

    # Initialising the Arduino Cloud client
    client = ArduinoCloudClient(
        device_id=DEVICE_ID, username=DEVICE_ID, password=SECRET_KEY
    )

    # Register the temperature variable with the callback
    client.register(
        "temperature", value=None, 
        on_write=on_temperature_changed)

    # Start the client to listen for changes
    client.start()

# Keep the script running to listen for changes
if __name__ == "__main__":
    try:
        main()
    except:
        exc_type, exc_value, exc_traceback = sys.exc_info() # Capture the exception details
        traceback.print_tb(exc_type, file=print) # Print the traceback to console
    finally:
        log_file.close()  # Always close file at the end
