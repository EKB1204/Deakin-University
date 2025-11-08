#include <ArduinoIoTCloud.h>
#include <Arduino_ConnectionHandler.h>
#include <Arduino_LSM6DS3.h>  // for accelerometer

// Replace these with your Wi-Fi credentials (phone hotspot)
const char SSID[]     = "Quack";
const char PASS[]     = "goosey120425";

// Cloud variables (must be defined in your Thing in Arduino Cloud)
float accelX;
float accelY;
float accelZ;

void initProperties() {
  ArduinoCloud.setThingId("f8d35e1a-6b6e-4fbe-9834-c1214390b2f1");  // Replace with your Thing ID from Arduino Cloud
  ArduinoCloud.addProperty(accelX, READ, 10 * SECONDS, NULL);
  ArduinoCloud.addProperty(accelY, READ, 10 * SECONDS, NULL);
  ArduinoCloud.addProperty(accelZ, READ, 10 * SECONDS, NULL);
}

WiFiConnectionHandler ArduinoIoTPreferredConnection(SSID, PASS);

void setup() {
  Serial.begin(9600);
  delay(1500);  // Allow serial to initialize

  // Initialize Cloud properties
  initProperties();

  // Begin cloud connection
  ArduinoCloud.begin(ArduinoIoTPreferredConnection);

  // Initialize LSM6DS3 sensor
  if (!IMU.begin()) {
    Serial.println("Failed to initialize IMU!");
    while (1);
  }
  Serial.println("LSM6DS3 initialized");
}

void loop() {
  ArduinoCloud.update();

  float x, y, z;
  if (IMU.accelerationAvailable()) {
    IMU.readAcceleration(x, y, z);
    accelX = x;
    accelY = y;
    accelZ = z;

    Serial.print("Accel X: "); Serial.print(accelX);
    Serial.print(" , Y: "); Serial.print(accelY);
    Serial.print(" , Z: "); Serial.println(accelZ);
  }
  
  delay(20);  // 50Hz sampling rate
}
