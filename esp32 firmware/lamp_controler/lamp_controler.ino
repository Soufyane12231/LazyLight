#include <NimBLEDevice.h>

//====================================================
// Configuration
//====================================================

#define DEVICE_NAME "LampController"

#define OUTPUT_PIN 23

#define SERVICE_UUID        "12345678-1234-1234-1234-1234567890ab"
#define CHARACTERISTIC_UUID "87654321-4321-4321-4321-ba0987654321"

//====================================================

bool lampState = false;

NimBLECharacteristic* pCharacteristic;

//====================================================
// Lamp Functions
//====================================================

void updateLamp()
{
    digitalWrite(OUTPUT_PIN, lampState);
}

void lampON()
{
    lampState = true;
    updateLamp();
}

void lampOFF()
{
    lampState = false;
    updateLamp();
}

void lampToggle()
{
    lampState = !lampState;
    updateLamp();
}

String getStatus()
{
    if (lampState)
        return "ON";

    return "OFF";
}

//====================================================
// BLE Server Callbacks
//====================================================

class ServerCallbacks : public NimBLEServerCallbacks
{

    void onConnect(NimBLEServer* server,
                   NimBLEConnInfo& connInfo) override
    {
        Serial.println();
        Serial.println("================================");
        Serial.println("Client Connected");
        Serial.println("================================");
    }

    void onDisconnect(NimBLEServer* server,
                      NimBLEConnInfo& connInfo,
                      int reason) override
    {
        Serial.println();
        Serial.println("Client Disconnected");

        NimBLEDevice::startAdvertising();

        Serial.println("Advertising Restarted");
    }

};

//====================================================
// Characteristic Callback
//====================================================

class CharacteristicCallbacks : public NimBLECharacteristicCallbacks
{

    void onWrite(NimBLECharacteristic* characteristic,
                 NimBLEConnInfo& connInfo) override
    {

        String cmd = String(characteristic->getValue().c_str());

        cmd.trim();

        cmd.toUpperCase();

        Serial.print("Command : ");
        Serial.println(cmd);

        if (cmd == "ON")
        {
            lampON();
        }

        else if (cmd == "OFF")
        {
            lampOFF();
        }

        else if (cmd == "TOGGLE")
        {
            lampToggle();
        }

        else if (cmd == "STATUS")
        {
            // nothing
        }

        else
        {
            Serial.println("Unknown command");
            return;
        }

        String state = getStatus();

        characteristic->setValue(state.c_str());

        Serial.print("Lamp : ");
        Serial.println(state);

    }

};

//====================================================

void setup()
{

    Serial.begin(115200);

    pinMode(OUTPUT_PIN, OUTPUT);

    lampOFF();

    Serial.println();
    Serial.println("================================");
    Serial.println("Lamp Controller");
    Serial.println("================================");

    //------------------------------------------------

    NimBLEDevice::init(DEVICE_NAME);

    NimBLEServer* server = NimBLEDevice::createServer();

    server->setCallbacks(new ServerCallbacks());

    //------------------------------------------------

    NimBLEService* service =
        server->createService(SERVICE_UUID);

    //------------------------------------------------

    pCharacteristic =
        service->createCharacteristic(
            CHARACTERISTIC_UUID,
            NIMBLE_PROPERTY::READ |
            NIMBLE_PROPERTY::WRITE
        );

    pCharacteristic->setCallbacks(new CharacteristicCallbacks());

    pCharacteristic->setValue("OFF");

    //------------------------------------------------

    service->start();

    //------------------------------------------------

    NimBLEAdvertising* advertising =
        NimBLEDevice::getAdvertising();

    advertising->setName(DEVICE_NAME);

    advertising->addServiceUUID(SERVICE_UUID);

    advertising->start();

    //------------------------------------------------

    Serial.println("BLE Advertising Started");

    Serial.print("Device Name : ");
    Serial.println(DEVICE_NAME);

    Serial.println("Waiting for BLE connection...");

}

//====================================================

void loop()
{

    delay(10);

}