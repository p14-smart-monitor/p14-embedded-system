# P14 Smart Air and Noise Monitoring

![Arduino](https://img.shields.io/badge/Arduino-Uno-00979D?logo=arduino)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python)
![IoT](https://img.shields.io/badge/IoT-ESP8266-orange)

**Istanbul Okan University | Group 25 | 2026**

## Project Overview

A multidisciplinary engineering design prototype for monitoring raw air sensor readings and sound events, providing local alerts and transferring data to ThingSpeak for mobile visualization.

## System Architecture

```mermaid
flowchart TD
 A[MQ-135] --> C[Arduino Uno]
 B[LM393] --> C
 C --> D[OLED, LEDs and Buzzer]
 C -->|USB serial| E[Python Bridge on PC]
 E -->|USB serial| F[ESP8266 ESP-01]
 F -->|Wi-Fi| G[ThingSpeak]
 G --> H[Progressive Web App]
```

## Hardware and Pin Configuration

| Component | Arduino pin |
|---|---|
| MQ-135 | A0 |
| LM393 | D3 |
| Passive buzzer | D6 |
| Green LED | D8 |
| Yellow LED | D9 |
| Red LED | D10 |
| SSD1306 OLED SDA | A4 |
| SSD1306 OLED SCL | A5 |

![Wiring diagram](hardware/Wiring_Diagram.png)

## Alarm Management

| Level | Status | Output |
|---|---|---|
| 0 | Normal | Green LED |
| 1 | Sound detected | Yellow LED |
| 2 | Air sensor alert | Red LED and buzzer |

Experimental air alert threshold: 250 ADC; recovery threshold: 240 ADC. Air alerts have priority.

## Repository Structure

- `arduino/`: Embedded source code
- `python/`: Serial bridge and dependencies
- `hardware/`: Component list and wiring diagram
- `documentation/`: Architecture and test results

## Installation

1. Install Arduino IDE and the Adafruit GFX and SSD1306 libraries. Open the Arduino sketch and select the correct board and port.
2. Connect the Arduino and ESP8266 USB adapter separately to the computer.
3. Install Python dependencies:

```bash
cd python
pip install -r requirements.txt
```

4. Configure the serial ports (development setup: Arduino COM10 at 9600 baud; ESP8266 COM9 at 115200 baud). Port assignments may differ.
5. Configure Wi-Fi and ThingSpeak credentials privately. Replace the API key placeholder only in a local, non-shared copy. Never commit real credentials.
6. Close Arduino Serial Monitor and run `python p14_canli_veri.py`.

The final source files and installation procedure should be verified before release.

## Cloud and Mobile Application

ThingSpeak fields: Field 1 — raw ADC; Field 2 — sound event (0/1); Field 3 — alarm level (0/1/2).

[Open mobile dashboard](https://p14-smart-monitor.github.io/)

## Documentation

- [Components](hardware/Components_List.md)
- [Wiring diagram](hardware/Wiring_Diagram.png)
- [System architecture](documentation/System_Architecture.md)
- [Test results](documentation/Test_Results.md)

## Limitations and Future Work

The MQ-135 reports raw ADC values, not calibrated pollutant concentrations. The LM393 detects sound events, not calibrated decibel levels. Cloud uploads require a computer running the Python bridge. This educational prototype is not a certified safety or medical device. Calibration, long-term reliability and independent wireless communication remain future work.

## Sustainable Development Goals

SDG 3 (Good Health and Well-Being), SDG 11 (Sustainable Cities and Communities), and SDG 13 (Climate Action) are thematic project alignments.

## Project Links

- [GitHub organization](https://github.com/p14-smart-monitor)
- [Web application repository](https://github.com/p14-smart-monitor/p14-smart-monitor.github.io)
