import serial
import time
from Serial_functions import find_serial_port

def read_serial(port_name, baud_rate=115200, timeout=2):
    try:
        with serial.Serial(port_name, baud_rate, timeout=timeout) as serial_port:
            while True:
                line = serial_port.readline().decode('utf-8').strip()
                print(line)
    except (UnicodeDecodeError, NameError, serial.SerialException) as e:
        print("Error:", e)

if __name__ == "__main__":
    port_name = find_serial_port()
    read_serial(port_name)
