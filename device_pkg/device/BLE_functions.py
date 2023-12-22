import asyncio
import struct
from bleak import discover, BleakClient, BleakScanner
import numpy as np
import pandas as pd

# def BLE_send_Data(int value):
# create a server
# create characteristic(read,notify)
# set the value

counter1 = 0
counter2 = 0

test_values1 = []
test_values2 = []
test_values3 = []
test_values4 = []
test_values5 = []

def callback1(sender, data):
    global test_values1
    value1 = struct.unpack('i', data)[0]
    test_values1.append(value1)

def callback2(sender, data):
    global test_values2
    value2 = struct.unpack('i', data)[0]
    test_values2.append(value2)
    #print(f"{sender}, {data}")

def callback3(sender, data):
    global test_values3
    value3 = struct.unpack('I', data)[0]
    test_values3.append(value3)

def callback4(sender, data):
    global test_values4
    value4 = struct.unpack('I', data)[0]
    test_values4.append(value4)
def callback6(sender, data):
    state = struct.unpack('I', data)[0]
    prestate = -1
    print(prestate)
    if (state == 0 and prestate !=state):
        print('Status: Idle')
    if (state == 1 and prestate !=state):
        print('Status: Running')
    if (state == 2 and prestate !=state):
        print('ASVReference in Progress')
    if (state == 3 and prestate !=state):
        BleakClient.disconnect()
        print('Status: Complete')
    if (prestate != state):
        prestate = state
    else:
        return -1

#converts array to dictionnary
def test_convert_dict(arr):
    a = np.array(arr)
    d = dict(zip(map(str, a)))
    print(d)
    return d

def convert_dict(arr1, arr2, arr3, arr4, arr5):

    len_array1, len_array2, len_array3, len_array4, len_array5 = len(arr1), len(arr2), len(arr3), len(arr4), len(arr5)
    max_len = max(len_array1, len_array2, len_array3, len_array4, len_array5)

    if not max_len == len_array1:
        arr1.extend(['0'] * (max_len - len_array1))
    if not max_len == len_array2:
        arr2.extend(['0'] * (max_len - len_array1))
    if not max_len == len_array3:
        arr3.extend(['0'] * (max_len - len_array3))
    if not max_len == len_array4:
        arr4.extend(['0'] * (max_len - len_array4))
    if not max_len == len_array5:
        arr5.extend(['0'] * (max_len - len_array5))

    df = np.column_stack((arr1, arr2, arr3, arr4, arr5))
    data = pd.DataFrame(df, columns=['Time [ms]', 'CE.Potential', 'WO.Potential', 'RE.Potential', 'Current'])
    print(df)
    return data

def safe_data1_excel(d):
    path = r"C:\Users\derek\OneDrive\Desktop\Test_excel\time1.xlsx"
    df = pd.DataFrame([d])
    with pd.ExcelWriter(path) as tulip:
        df.to_excel(excel_writer=tulip,sheet_name='alpha')

def safe_data2_excel(d):
    path = r"C:\Users\derek\OneDrive\Desktop\Test_excel\ce_pot2.xlsx"
    df = pd.DataFrame([d])
    with pd.ExcelWriter(path) as tulip:
        df.to_excel(excel_writer=tulip, sheet_name='alpha')

def safe_data1_csv(d):
    path = r"C:\Users\derek\OneDrive\Desktop\Test_csv\time.txt"
    (d.to_csv(path, sep='\t'))

def safe_data2_csv(d):
    path = r"C:\Users\derek\OneDrive\Desktop\Test_csv\ce_pot.csv"
    df = pd.DataFrame([d])
    df.to_csv(path, index = False)

# transforms bytearray into float type
def callback_BLE1(sender, data):
    global value1
    # 'f' is for float
    print('notify')
    value = struct.unpack('f', data)[0]
    value1.append(value)


# allows the central to read data from a arduino device and prints it
#
async def read_one_data():
    print("Searching")
    devices = await discover()
    await asyncio.sleep(5)
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            found = True
            async with BleakClient(d.address, timeout = 60) as client:
                print("connected")
                await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback1)
                await asyncio.sleep(10)

            #print(counter1)
            #print(counter2)

#creates a queue where you can put some values in

async def connect():
    print("Searching")
    devices = await discover()
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            return d
    return 0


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
async def read_safe_data():

    print("Searching")
    devices = await discover()
    await asyncio.sleep(5)
    for d in devices:
        print(d.name)
        if "Potentiostat" == d.name:
            print("Found Peripheral:")
            print(d.address)
            async with BleakClient(d.address, timeout = 60000) as client:
                print("connected")
                await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback1)
                await client.start_notify("d61586d5-69d9-11ee-8c99-0242ac120002", callback2)
                await client.start_notify("d61586d4-69d9-11ee-8c99-0242ac120002", callback3)
                await client.start_notify("d61586d7-69d9-11ee-8c99-0242ac120002", callback6)
                await asyncio.sleep(1500)

                convert_dict(test_values1, test_values2, test_values3, test_values4, test_values5)
                safe_data1_csv(convert_dict(test_values1, test_values2, test_values3, test_values4, test_values5))
                break
    return 0

if __name__ == "__main__":
    asyncio.run(read_safe_data())
