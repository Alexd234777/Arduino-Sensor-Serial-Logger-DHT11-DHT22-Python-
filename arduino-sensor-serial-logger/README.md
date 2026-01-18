# Arduino Sensor Serial Logger (DHT11/DHT22 + Python)

Logs temperature and humidity from an Arduino-connected DHT sensor to a CSV file over Serial.

This repo supports **two modes**:
- **Serial mode (hardware):** Arduino streams CSV over Serial; Python logs it to `logs/sensor_log.csv`.
- **File mode (no hardware):** Python reads `samples/sample_serial_output.txt` and logs it the same way.

## Features
- Arduino (C++): reads DHT11/DHT22 every 2 seconds
- Outputs CSV over Serial: `timestamp_ms,temperature_c,humidity_pct`
- Python: listens on Serial **or** reads a sample file and appends readings to a CSV log
- Handles invalid reads by emitting `NaN` values for visibility

## Hardware (for Serial Mode)
- Arduino (Uno/Nano/etc.)
- DHT11 or DHT22 sensor
- Jumper wires
- (If using bare 4-pin sensor) 10k pull-up resistor from VCC to DATA

## Wiring
- DHT VCC → 5V (or 3.3V depending on module)
- DHT GND → GND
- DHT DATA → D2

## Arduino Setup
1. Open `arduino/sensor_serial_logger.ino` in Arduino IDE
2. Set `DHTTYPE` to `DHT11` or `DHT22` depending on your sensor
3. Install the DHT library:
   - Arduino IDE → Library Manager → search **“DHT sensor library” (Adafruit)** and install
4. Select your board + port and upload
5. Open Serial Monitor at **9600 baud** to confirm output

## Python Setup
### Install dependency (Serial mode only)
```bash
pip install pyserial
```

### Run (File Mode: works without Arduino)
```bash
python tools/serial_logger.py --input-file samples/sample_serial_output.txt --out logs/sensor_log.csv
```

### Run (Serial Mode: with Arduino)
- Windows:
```bash
python tools/serial_logger.py --port COM3 --out logs/sensor_log.csv
```
- macOS:
```bash
python tools/serial_logger.py --port /dev/tty.usbmodemXXXX --out logs/sensor_log.csv
```
- Linux:
```bash
python tools/serial_logger.py --port /dev/ttyACM0 --out logs/sensor_log.csv
```

## Example Serial Output
```
timestamp_ms,temperature_c,humidity_pct
2000,23.41,44.12
4000,23.39,44.20
6000,NaN,NaN
```

## Notes / Troubleshooting
- Opening the serial port usually resets the Arduino — the Python script waits ~2 seconds for reboot.
- If you see frequent `NaN`, check wiring, power, sensor type, and increase read interval (try 3000–5000ms).
