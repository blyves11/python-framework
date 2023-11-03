import asyncio
import bleak

#def BLE_send_Data(int value):
   #create a server
#create characteristic(read,notify)
    #set the value
async def BLE_found(Device_name):
    device = None
    discovered_devices = await bleak.BleakScanner.discover()
    for p in discovered_devices:
        if p.name == Device_name:
            device = p
            break
    print(device)

async def read_one_data():
    print("Searching")
    if(BLE_found('Galaxy S9+')!=None):
        device = BLE_found('Galaxy S9+')
        async with bleak.BleakClient(device) as client:
            await client.connect()
            value1 = await client.read_gatt_char('X')
            print(value1)
            value2 = await client.read_gatt_char('X')
            print(value2)
            value3 = await client.read_gatt_char('X')
            print(value3)
    else:
        print("Nothing")

asyncio.run(BLE_found('Galaxy S9+'))

