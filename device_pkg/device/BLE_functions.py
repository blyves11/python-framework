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
        print("d.name")
        if "Potentiostat" == d.name:
            print('Found Peripheral')
            found = True
            async with BleakClient(d.address) as client:
                print("connected")



#asyncio.run(BLE_found('Potentiostat'))
asyncio.run(read_one_data())
