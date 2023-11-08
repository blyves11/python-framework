import asyncio
from bleak import discover, BleakClient

#def BLE_send_Data(int value):
   #create a server
#create characteristic(read,notify)
    #set the value
async def BLE_found(Device_name):
    device = None
    discovered_devices = await discover()
    await asyncio.sleep(1)
    for p in discovered_devices:
        print(p)
        if (p.name == Device_name):
            device = p.name
            print('Found')
            break
    print(device)
    return device

async def read_one_data():
    print("Searching")
    print("1")
    #device = BLE_found(Device_name)
    async with BleakClient("D9:9D:24:C4:DD:6E") as client:
        print("1")
        await client.connect()
        if (not client.is_connected()):
            raise "client not connected"

        services = await client.get_services()
        for service in services:
            print('1')

            """ value1 = await client.read_gatt_char('d61586d3-69d9-11ee-8c99-0242ac120002')
                print(value1)
                value2 = await client.read_gatt_char('d61586d4-69d9-11ee-8c99-0242ac120002')
                print(value2)
                value3 = await client.read_gatt_char('d61586d5-69d9-11ee-8c99-0242ac120002')
                print(value3)
            """
#asyncio.run(BLE_found('Potentiostat'))
asyncio.run(read_one_data())
