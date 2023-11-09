import asyncio
from bleak import discover, BleakClient, BleakScanner

#def BLE_send_Data(int value):
   #create a server
#create characteristic(read,notify)
    #set the value
counter = 0
def callback (sender,data):
    global counter
    counter = counter + 1
    print(f"{sender}, {data},{counter}")


async def read_one_data():
    print("Searching")
    found = False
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
                #value1 = await client.read_gatt_char("d61586d3-69d9-11ee-8c99-0242ac120002")
                await client.start_notify("d61586d3-69d9-11ee-8c99-0242ac120002", callback)
                await asyncio.sleep(1)
            print(counter)


asyncio.run(read_one_data())
