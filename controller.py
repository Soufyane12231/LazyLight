import asyncio

from PySide6.QtCore import QObject

from ble_controller import BLEController


class AppController(QObject):

    def __init__(self, dashboard):

        super().__init__()

        self.dashboard = dashboard

        self.ble = BLEController()

        self.lamp_state = False

    # ==========================================================
    # Connect BLE
    # ==========================================================

    async def connect_ble(self):

        self.dashboard.set_connecting()

        self.dashboard.add_log("Opening BLE connection...")

        success = await self.ble.connect()

        if success:

            self.dashboard.set_connection_status(True)

            self.dashboard.add_log("Connected to ESP32")

        else:

            self.dashboard.set_connection_failed()

            self.dashboard.add_log("Connection failed")

    # ==========================================================
    # Disconnect BLE
    # ==========================================================

    async def disconnect_ble(self):

        self.dashboard.add_log("Disconnecting...")

        success = await self.ble.disconnect()

        if success:

            self.dashboard.set_connection_status(False)

            self.dashboard.add_log("BLE disconnected")

        else:

            self.dashboard.add_log("Error while disconnecting")

    # ==========================================================
    # Toggle Lamp
    # ==========================================================

    async def toggle_lamp(self):

        success = await self.ble.toggle()

        if not success:

            self.dashboard.add_log("Failed to send TOGGLE command")

            return

        self.lamp_state = not self.lamp_state

        self.dashboard.set_lamp_state(self.lamp_state)

        if self.lamp_state:

            self.dashboard.add_log("Lamp ON")

        else:

            self.dashboard.add_log("Lamp OFF")

    # ==========================================================
    # Turn ON
    # ==========================================================

    async def turn_on(self):

        success = await self.ble.turn_on()

        if success:

            self.lamp_state = True

            self.dashboard.set_lamp_state(True)

            self.dashboard.add_log("Lamp ON")

    # ==========================================================
    # Turn OFF
    # ==========================================================

    async def turn_off(self):

        success = await self.ble.turn_off()

        if success:

            self.lamp_state = False

            self.dashboard.set_lamp_state(False)

            self.dashboard.add_log("Lamp OFF")

    # ==========================================================
    # Close Application
    # ==========================================================

    async def close(self):

        self.dashboard.add_log("Closing application...")

        await self.disconnect_ble()

        self.dashboard.add_log("Application closed")