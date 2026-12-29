/*
  IntelliCare Patch — ESP32 integration starter
  IMPORTANT:
  - This is a connectivity/template sketch, not validated medical firmware.
  - Set API_URL to your computer's LAN IP address.
  - Replace placeholder sensor values with correctly wired, calibrated sensors.
  - MAX30102/ECG acquisition is intentionally not represented as clinically accurate.
*/
#include <WiFi.h>
#include <HTTPClient.h>

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* API_URL = "http://192.168.1.10:5000/api/readings"; // change this
const int ECG_PIN = 34; // AD8232 analog output to GPIO34

unsigned long lastSend = 0;

void setup() {
  Serial.begin(115200);
  pinMode(ECG_PIN, INPUT);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWi-Fi connected");
}

void loop() {
  if (millis() - lastSend < 2000) return;
  lastSend = millis();

  // Replace these placeholders with readings from calibrated sensor libraries.
  float ecg = analogRead(ECG_PIN);
  float heartRate = 76.0;   // TODO: calculate from validated pulse sensor data
  float spo2 = 98.0;        // TODO: obtain from MAX30102 with signal-quality checks
  float temperature = 36.7; // TODO: obtain from a suitable temperature sensor

  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;
    http.begin(API_URL);
    http.addHeader("Content-Type", "application/json");
    String body = "{\"heart_rate\":" + String(heartRate, 1) +
                  ",\"spo2\":" + String(spo2, 1) +
                  ",\"temperature\":" + String(temperature, 1) +
                  ",\"ecg\":" + String(ecg, 1) +
                  ",\"source\":\"esp32-template\"}";
    int code = http.POST(body);
    Serial.printf("POST status: %d\n", code);
    http.end();
  }
}
