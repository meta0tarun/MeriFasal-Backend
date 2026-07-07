// Meri Fasal - Arduino UNO Firmware (USB Serial Version)
const int sensorPin = A0;   // Soil Moisture Sensor
const int relayPin = 8;     // Water Pump Relay (Pin 8)

void setup() {
  Serial.begin(9600);       // Communication with Laptop Bridge
  pinMode(relayPin, OUTPUT);
  digitalWrite(relayPin, HIGH); // Start with Pump OFF (Active-Low Relay)
}

void loop() {
  // 1. Read Moisture
  int rawValue = analogRead(sensorPin);
  // Calibration: 1023 is dry, ~200 is wet. Adjust map() based on your sensor.
  float moisturePercent = map(rawValue, 1023, 200, 0, 100);
  moisturePercent = constrain(moisturePercent, 0, 100);

  // 2. Send to Laptop Bridge via USB
  // Format: "DATA:45.5"
  Serial.print("DATA:");
  Serial.println(moisturePercent);

  // 3. Listen for commands from Laptop Bridge
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();

    if (command == "PUMP_ON") {
      digitalWrite(relayPin, LOW);  // Turn ON
      Serial.println("CONFIRM:ON");
    } else if (command == "PUMP_OFF") {
      digitalWrite(relayPin, HIGH); // Turn OFF
      Serial.println("CONFIRM:OFF");
    }
  }

  delay(2000); // Check every 2 seconds
}
