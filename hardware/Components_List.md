
# P14 Smart Air and Noise Monitoring

## Hardware Components List

Istanbul Okan University
Engineering Design Project
Group 25 - 2026

## Main Hardware Components

| Component | Quantity | Purpose |
|---|---:|---|
| Arduino Uno | 1 | Main microcontroller |
| MQ-135 | 1 | Air sensor monitoring |
| LM393 Sound Sensor | 1 | Sound event detection |
| ESP8266 ESP-01 | 1 | Wireless communication |
| ESP8266 USB Adapter | 1 | Serial communication |
| SSD1306 OLED Display | 1 | Local data visualization |
| Green LED | 1 | Normal status indicator |
| Yellow LED | 1 | Sound event indicator |
| Red LED | 1 | Air sensor alert indicator |
| Passive Buzzer | 1 | Audible alert |
| Breadboard | 1 | Circuit assembly |
| Resistors | As required | LED current protection |
| Jumper Wires | As required | Electrical connections |
| USB Cables | 2 | Power and serial communication |

## Arduino Uno Pin Configuration

| Component | Arduino Pin |
|---|---|
| MQ-135 Analog Output | A0 |
| LM393 Digital Output | D3 |
| Buzzer | D6 |
| Green LED | D8 |
| Yellow LED | D9 |
| Red LED | D10 |
| OLED SDA | A4 |
| OLED SCL | A5 |

## Communication Configuration

- Arduino Serial Baud Rate: 9600
- ESP8266 Serial Baud Rate: 115200
- OLED I2C Address: 0x3C
- Cloud Platform: ThingSpeak
- Communication Bridge: Python
- Mobile Interface: Progressive Web App

## Alarm Configuration

| Level | Status | Output |
|---|---|---|
| 0 | Normal | Green LED |
| 1 | Sound Detected | Yellow LED |
| 2 | Air Sensor Alert | Red LED and Buzzer |

## Experimental Thresholds

- Air Alert Threshold: 250 ADC
- Air Alert Recovery Threshold: 240 ADC

## Technical Limitations

The MQ-135 sensor provides raw ADC measurements,
not calibrated pollutant concentrations.

The LM393 sensor detects sound events rather
than calibrated sound pressure levels in decibels.

The ESP8266 communicates through a computer-based
Python serial bridge in the current implementation.

The prototype is intended for educational purposes
and is not a certified environmental safety device.

## Project Information

Project Code: P14
Group: 25
University: Istanbul Okan University
Year: 2026

Live Application:
https://p14-smart-monitor.github.io/
