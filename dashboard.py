from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
)

from PySide6.QtCore import Qt

from PySide6.QtGui import QFont

from config import (
    APP_NAME,
    APP_VERSION,
    HOTKEY
)


class Dashboard(QWidget):

    def __init__(self):

        super().__init__()

        # -------------------------------------------------
        # Window
        # -------------------------------------------------

        self.setWindowTitle(APP_NAME)

        self.setFixedSize(360, 330)

        # -------------------------------------------------
        # Global Style
        # -------------------------------------------------

        self.setStyleSheet("""

        QWidget{
            background:#1F2128;
            color:white;
            font-family:Segoe UI;
        }

        QFrame{
            background:#2A2D36;
            border-radius:12px;
        }

        QPushButton{

            background:#3A86FF;

            border:none;

            border-radius:10px;

            color:white;

            font-size:12pt;

            font-weight:bold;

            padding:10px;
        }

        QPushButton:hover{

            background:#5396FF;

        }

        QPushButton:pressed{

            background:#2F6FD8;

        }

        """)

        self.build_ui()
            # ==========================================================
    # Build User Interface
    # ==========================================================

    def build_ui(self):

        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(20, 20, 20, 20)

        main_layout.setSpacing(15)

        # ======================================================
        # Title
        # ======================================================

        title = QLabel("💡 LazyLight")

        title.setAlignment(Qt.AlignCenter)

        title.setFont(QFont("Segoe UI", 18, QFont.Bold))

        main_layout.addWidget(title)

        # ======================================================
        # Subtitle
        # ======================================================

        subtitle = QLabel(
            "Control your light\nwithout leaving your keyboard."
        )

        subtitle.setAlignment(Qt.AlignCenter)

        subtitle.setStyleSheet(
            """
            color:#B0B3B8;
            font-size:10pt;
            """
        )

        main_layout.addWidget(subtitle)

        # ======================================================
        # BLE CARD
        # ======================================================

        bleCard = QFrame()

        bleLayout = QVBoxLayout(bleCard)

        bleLayout.setContentsMargins(15,8,15,8)

        bleTitle = QLabel("BLE Connection")

        bleTitle.setFont(QFont("Segoe UI", 10, QFont.Bold))

        self.connection = QLabel("🔴 Disconnected")

        self.connection.setFont(QFont("Segoe UI", 10))

        bleLayout.addWidget(bleTitle)

        bleLayout.addWidget(self.connection)

        main_layout.addWidget(bleCard)

        # ======================================================
        # Lamp CARD
        # ======================================================

        lampCard = QFrame()

        lampLayout = QVBoxLayout(lampCard)

        lampLayout.setContentsMargins(15, 12, 15, 12)

        lampTitle = QLabel("Lamp Status")

        lampTitle.setFont(QFont("Segoe UI", 10, QFont.Bold))

        self.state = QLabel("💡 OFF")

        self.state.setFont(QFont("Segoe UI", 10, QFont.Bold))

        lampLayout.addWidget(lampTitle)

        lampLayout.addWidget(self.state)

        main_layout.addWidget(lampCard)

        # ======================================================
        # Toggle Button
        # ======================================================

        self.toggleButton = QPushButton("Toggle Lamp")

        self.toggleButton.setMinimumHeight(45)

        main_layout.addWidget(self.toggleButton)

        # ======================================================
        # Shortcut
        # ======================================================

        shortcut = QLabel(
            f"Shortcut : {HOTKEY.upper()}"
        )

        shortcut.setAlignment(Qt.AlignCenter)

        shortcut.setStyleSheet(
            """
            color:#8E9297;
            font-size:9pt;
            """
        )

        main_layout.addWidget(shortcut)

        self.setLayout(main_layout)
            # ==========================================================
    # Dashboard Functions
    # ==========================================================

    def add_log(self, message):
        """
        Conservée uniquement pour rester compatible
        avec controller.py.
        """
        print(message)

    # ==========================================================

    def set_connection_status(self, connected):

        if connected:

            self.connection.setText("🟢 Connected")

            self.connection.setStyleSheet("""
                color:#2ECC71;
                font-weight:bold;
            """)

        else:

            self.connection.setText("🔴 Disconnected")

            self.connection.setStyleSheet("""
                color:#E74C3C;
                font-weight:bold;
            """)

    # ==========================================================

    def set_connecting(self):

        self.connection.setText("🟡 Connecting...")

        self.connection.setStyleSheet("""
            color:#F1C40F;
            font-weight:bold;
        """)

    # ==========================================================

    def set_connection_failed(self):

        self.connection.setText("🔴 Connection Failed")

        self.connection.setStyleSheet("""
            color:#E74C3C;
            font-weight:bold;
        """)

    # ==========================================================

    def set_lamp_state(self, state):

        if state:

            self.state.setText("💡 ON")

            self.state.setStyleSheet("""
                color:#FFD54F;
                font-size:16pt;
                font-weight:bold;
            """)

        else:

            self.state.setText("💡 OFF")

            self.state.setStyleSheet("""
                color:#A0A0A0;
                font-size:16pt;
                font-weight:bold;
            """)