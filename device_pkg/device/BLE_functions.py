import asyncio
import struct
from bleak import discover, BleakClient, BleakScanner

# def BLE_send_Data(int value):
# create a server
# create characteristic(read,notify)
# set the value

counter1 = 0
counter2 = 0
value1 = []

def callback1(sender, data):
    global counter1
    counter1 = counter1 + 1
    print(f"{sender}, {data}")


def callback2(sender, data):
    global counter2
    counter2 = counter2 + 1
    print(f"{sender}, {data}")



# transforms bytearray into float type
def callback_BLE1(sender, data):
    global value1
    # 'f' is for float
    print('notify')
    value = struct.unpack('f', data)
    value1.append(value)


# allows the central to read data from a arduino device and prints it
#
"""async def read_one_data():
    print("Searching")
    devices = await discover()
    await asyncio.sleep(1)
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            found = True
            async with BleakClient(d.address, timeout = 60) as client:
                print("connected")
                await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback1)
                await client.start_notify("d61586d4-69d9-11ee-8c99-0242ac120002", callback2)
                await asyncio.sleep(1)
            print(counter1)
            print(counter2)

#creates a queue where you can put some values in
"""


async def connect():
    print("Searching")
    devices = await discover()
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            return d


async def read_data(d):

    print('trying to connect')
    async with BleakClient(d.address, timeout=12000) as client:
        print("connected")
        await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback_BLE1)
        await asyncio.sleep(2)
        # part to test this function


"""async def main():

    t = await connect()
    await read_data(t)
"""
if __name__ == "__main__":
    asyncio.run(main())
