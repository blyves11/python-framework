import asyncio
from bleak import discover, BleakClient, BleakScanner

#def BLE_send_Data(int value):
   #create a server
#create characteristic(read,notify)
    #set the value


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
                value1 = await client.read_gatt_char("d61586d3-69d9-11ee-8c99-0242ac120002")
                print(value1)
            break
    else:
        print("No Peripheral")

asyncio.run(read_one_data())
