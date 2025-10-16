import csv
import serial
import serial.tools.list_ports

def find_serial_port():
    serial_ports = list(serial.tools.list_ports.comports())
    port = None
    for p in serial_ports:
        print(p.name)
        print(p.description)

    print("end loop 1")
    for p in serial_ports:
        print(p.description)
        # do not take other ports on some computers it selects wrong ports
        # this line is there to avoid other ports that have been a problem in the past
        if "Bluetooth" in p.description or "Intel(R)" in p.description or "Prolific" in p.description or "ThinkPad" in p.description or "n/a" in p.description:
            continue

        if ("Serial Device" or "Serielles USB-Gerät" or "GENERIC_WB55CGUX" in p.description):
            port = p
            print(f'Using serial port name: {p.name} and description: {p.description}')
            if 'cu.' in p.name:
                p.name = p.name.replace('cu.', '/dev/tty.')
            return p.name

        elif "CH340" in p.description:
            port = p
            print(f'Using serial port {p.name}')
            return p.name
    print("No port found.")
    return None



def save_data():

    print("saving data")


if __name__ == "__main__":
    find_serial_port()