/*
  Arduino Sensor Serial Logger (DHT11/DHT22)
  -------------------------------------------------
  Reads temperature and humidity from a DHT sensor and outputs CSV to Serial:

    timestamp_ms,temperature_c,humidity_pct

  Notes:
  - Set DHTTYPE to DHT11 or DHT22 depending on your sensor.
  - Default DATA pin is D2.
*/

#include <DHT.h>

#define DHTPIN 2       // Data pin connected to DHT sensor
#define DHTTYPE DHT22  // Change to DHT11 if using DHT11

DHT dht(DHTPIN, DHTTYPE);

const unsigned long READ_INTERVAL_MS = 2000;
unsigned long lastReadMs = 0;

void setup() {
  Serial.begin(9600);
  delay(500);

  dht.begin();

  // CSV header
  Serial.println("timestamp_ms,temperature_c,humidity_pct");
}

void loop() {
  unsigned long now = millis();
  if (now - lastReadMs < READ_INTERVAL_MS) return;
  lastReadMs = now;

  float humidity = dht.readHumidity();
  float tempC = dht.readTemperature();

  // Handle sensor read failures
  if (isnan(humidity) || isnan(tempC)) {
    Serial.print(now);
    Serial.println(",NaN,NaN");
    return;
  }

  Serial.print(now);
  Serial.print(",");
  Serial.print(tempC, 2);
  Serial.print(",");
  Serial.println(humidity, 2);
}
