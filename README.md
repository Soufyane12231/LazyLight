# 💡 LazyLight

> Control your room light without leaving your keyboard.

LazyLight is a low-cost smart lighting system combining **Python, Bluetooth Low Energy (BLE), ESP32, and relay control** to control a physical lamp from a PC keyboard. :contentReference[oaicite:1]{index=1}

## 🚀 Features

- 💡 PC keyboard control
- ⌨️ Custom ON/OFF shortcut
- 📡 Bluetooth Low Energy communication
- 🖥️ Desktop dashboard
- 🔌 ESP32 + relay control
- 🧩 Modular software architecture :contentReference[oaicite:2]{index=2}

## 🏗️ Architecture

```text
PC / Laptop
    │
    │ Keyboard Shortcut
    ▼
Python Application
    │
    │ BLE
    ▼
  ESP32
    │
    │ GPIO 23
    ▼
 Relay
    │
    ▼
💡 Lamp 
