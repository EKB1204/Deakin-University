import serial
import random
import time
from datetime import datetime

# set baud rate, same speed as set in your Arduino sketch.
boud_rate = 9600

# set serial port as suits your operating system
s = serial.Serial('/dev/tty.usbmodem1101', boud_rate, timeout=5)

# waiting for the serial connection to be established
time.sleep(3)  

while True:  # infinite loop, keep running
    
    # Generating a random number between 1 and 4.
    data_send = random.randint(1, 4)
    #
    # write to serial port, set data encoding. 
    s.write(bytes(str(data_send), 'utf-8'))
    #
    # get current timestamp
    timestamp = datetime.now().strftime("%H:%M:%S")
    #
    # print message with timestamp
    print(f"[{timestamp}] Sending random number >>> {data_send}")
    # 
    # readline keeps reading until a newline found in the data stream.
    # Unlike write above, we just send an integer with no newline.
    # You should receive data the same way as it is sent.
    # 
    d = s.readline().decode("utf-8")
    print(f"[{timestamp}] Recvd  <<< {d}")
    #
    print(f"Sleeping for {data_send} seconds...\n")
    #
    # sleep for the number of seconds sent
    time.sleep(data_send)  
    #
    print("Ready for the next number.\n")
    #
    time.sleep(1)