// UNTESTED SKELETON (H owns). Flood node: JSN-SR04T -> water level -> MQTT.
// GOTCHAS: ADC2 pins are unusable while Wi-Fi is on (use ADC1: GPIO32-39).
//          JSN-SR04T has a ~20-25 cm blind zone: mount accordingly.
#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include "config.h"

WiFiClient net;
PubSubClient mqtt(net);

float readDistanceCm() {
  float s[5];
  for (int i = 0; i < 5; i++) {               // median of 5 kills ultrasonic spikes
    digitalWrite(TRIG_PIN, LOW);  delayMicroseconds(4);
    digitalWrite(TRIG_PIN, HIGH); delayMicroseconds(12);
    digitalWrite(TRIG_PIN, LOW);
    long us = pulseIn(ECHO_PIN, HIGH, 30000);
    s[i] = us ? us * 0.0343f / 2.0f : NAN;
    delay(60);
  }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4 - i; j++)
    if (!(s[j] <= s[j + 1])) { float t = s[j]; s[j] = s[j + 1]; s[j + 1] = t; }
  return s[2];
}

void ensureLinks() {
  if (WiFi.status() != WL_CONNECTED) {
    WiFi.begin(WIFI_SSID, WIFI_PASS);
    for (int i = 0; i < 40 && WiFi.status() != WL_CONNECTED; i++) delay(500);
  }
  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  for (int i = 0; i < 5 && !mqtt.connected(); i++) {
    if (!mqtt.connect(NODE_ID)) delay(1000);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  ensureLinks();
  float dist = readDistanceCm();
  if (!isnan(dist) && mqtt.connected()) {
    JsonDocument doc;
    doc["node_id"] = NODE_ID;
    doc["module"] = "flood";
    doc["lat"] = NODE_LAT;
    doc["lon"] = NODE_LON;
    doc["water_level_cm"] = SENSOR_MOUNT_HEIGHT_CM - dist;  // height above baseline
    char buf[256];
    size_t n = serializeJson(doc, buf);
    mqtt.publish("aegis/" NODE_ID "/telemetry", (const uint8_t*)buf, n);
    Serial.printf("level=%.1f cm\n", SENSOR_MOUNT_HEIGHT_CM - dist);
  }
  mqtt.loop();
  delay(SLEEP_SECONDS * 1000UL);  // v2: deep sleep + faster interval when level rising
}
