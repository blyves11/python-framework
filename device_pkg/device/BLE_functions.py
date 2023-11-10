import asyncio
from bleak import discover, BleakClient, BleakScanner

#def BLE_send_Data(int value):
   #create a server
#create characteristic(read,notify)
    #set the value
counter1 = 0
counter2 = 0
def callback1 (sender,data):
    global counter1
    counter1 = counter1 + 1
    print(f"{sender}, {data}")
def callback2 (sender,data):
    global counter2
    counter2 = counter2 + 1
    print(f"{sender}, {data}")

async def read_one_data():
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


asyncio.run(read_one_data())
