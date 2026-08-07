import asyncio
import keyboard

from config import HOTKEY


class KeyboardListener:

    def __init__(self, loop, controller):

        self.loop = loop
        self.controller = controller
        self.running = False

    # ==========================================================
    # Start Listener
    # ==========================================================

    def start(self):

        if self.running:
            return

        self.running = True

        keyboard.add_hotkey(
            HOTKEY,
            self.toggle_callback
        )

        print(f"Keyboard shortcut '{HOTKEY}' registered.")

    # ==========================================================
    # Hotkey Callback
    # ==========================================================

    def toggle_callback(self):

        asyncio.run_coroutine_threadsafe(
            self.controller.toggle_lamp(),
            self.loop
        )

    # ==========================================================
    # Stop Listener
    # ==========================================================

    def stop(self):

        if not self.running:
            return

        keyboard.unhook_all_hotkeys()

        self.running = False

        print("Keyboard listener stopped.")