import asyncio
import bleak

async def BLE_read_data(char_uuid):
    async with bleak.connect(char_uuid) as client:
        await client.connect()
        print("Device connecBted")
        float data = await client.read_gatt_char("char_uuid")
        return data

#def BLE_send_Data(int value):
   #create a server
#create characteristic(read,notify)
    #set the value

