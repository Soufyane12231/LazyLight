import os
import sys


def resource_path(relative_path):
    """Return absolute path to resource (works for development and PyInstaller)."""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
import sys
import asyncio

from PySide6.QtWidgets import QApplication


from qasync import QEventLoop, asyncClose

from dashboard import Dashboard
from controller import AppController
from keyboard_listener import KeyboardListener


class MainWindow(Dashboard):

    def __init__(self):

        super().__init__()

        self.controller = AppController(self)

        self.loop = asyncio.get_event_loop()

        self.keyboard = KeyboardListener(
            self.loop,
            self.controller
        )

        # --------------------------------------
        # Buttons
        # --------------------------------------

        self.toggleButton.clicked.connect(
            lambda: asyncio.create_task(
                self.controller.toggle_lamp()
            )
        )

        
    # ------------------------------------------
    # Startup
    # ------------------------------------------

    async def startup(self):

        self.add_log("Starting application...")

        self.keyboard.start()

        await self.controller.connect_ble()

        self.add_log("Application ready.")

    # ------------------------------------------
    # Close Event
    # ------------------------------------------

    @asyncClose
    async def closeEvent(self, event):

        self.add_log("Closing application...")

        self.keyboard.stop()

        await self.controller.disconnect_ble()

        self.add_log("Goodbye!")

        event.accept()


def main():

    app = QApplication(sys.argv)
    loop = QEventLoop(app)

    asyncio.set_event_loop(loop)

    window = MainWindow()

    window.show()

    loop.create_task(
        window.startup()
    )

    with loop:

        loop.run_forever()


if __name__ == "__main__":

    main()