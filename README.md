# Environmental Sensor Logger

Gildas Pacifique Niyonkuru
Czech University of Life Sciences Prague

---

## About

This is my semester project for the Software/Firmware track.
The idea is to log temperature and humidity from a DHT22 sensor on an Arduino Uno.

I don't have the hardware yet so I made a Python simulator that generates readings
and saves them to a database. The Arduino firmware is ready to use when I get the parts.

---

## Files

- `sensor_logger.ino` — Arduino code that reads the DHT22 sensor
- `simulator.py` — simulates the sensor and saves data to a database
- `plot_data.py` — reads the database and shows a simple plot

---

## Wiring

- DHT22 VCC → 5V
- DHT22 GND → GND
- DHT22 DATA → Pin 2
- 10k resistor between VCC and DATA

---

## How to run

```bash
pip install matplotlib
python simulator.py
```

To plot:
```bash
python plot_data.py
```

---

## Notes

The simulator runs until you press Ctrl+C.
The database file readings.db is created automatically.
Once I have the Arduino I will replace the simulator with real serial port reading.