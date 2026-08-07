from bleak import BleakClient
from config import DEVICE_ADDRESS, CHARACTERISTIC_UUID


class BLEController:

    def __init__(self):

        self.client = BleakClient(DEVICE_ADDRESS)

    # ------------------------------------------------------
    # Connect
    # ------------------------------------------------------

    async def connect(self):

        try:

            print("Opening BLE connection...")

            await self.client.connect()

            if self.client.is_connected:

                print("BLE Connected!")

                return True

            return False

        except Exception as e:

            print(f"Connection error : {e}")

            return False

    # ------------------------------------------------------
    # Disconnect
    # ------------------------------------------------------

    async def disconnect(self):

        try:

            if self.client.is_connected:

                await self.client.disconnect()

                print("BLE disconnected")

            return True

        except Exception as e:

            print(f"Disconnect error : {e}")

            return False

    # ------------------------------------------------------
    # Send Command
    # ------------------------------------------------------

    async def send_command(self, command):

        try:

            if not self.client.is_connected:

                print("Device not connected")

                return False

            print(f"Sending : {command}")

            await self.client.write_gatt_char(
                CHARACTERISTIC_UUID,
                command.encode()
            )

            return True

        except Exception as e:

            print(f"Send error : {e}")

            return False

    # ------------------------------------------------------
    # Commands
    # ------------------------------------------------------

    async def toggle(self):

        return await self.send_command("TOGGLE")

    async def turn_on(self):

        return await self.send_command("ON")

    async def turn_off(self):

        return await self.send_command("OFF")

    async def get_status(self):

        return await self.send_command("STATUS")