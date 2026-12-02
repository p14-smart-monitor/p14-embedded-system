
# P14 Smart Air and Noise Monitoring
## System Architecture

### 1. Project Information

- University: Istanbul Okan University
- Project Code: P14
- Group: 25
- Year: 2026
- Project Type: Multidisciplinary Engineering Design

### 2. System Overview

The P14 Smart Air and Noise Monitoring system is an
IoT-based environmental monitoring prototype designed
to detect air sensor changes and sound events.

The system combines embedded hardware, serial
communication, cloud services and a mobile-friendly
Progressive Web App.

### 3. System Architecture Diagram

```mermaid
flowchart TD
    A[MQ-135 Air Sensor] --> C[Arduino Uno]
    B[LM393 Sound Sensor] --> C
    C --> D[OLED Display]
    C --> E[LED Indicators]
    C --> F[Buzzer]
    C --> G[Python Serial Bridge]
    G --> H[ESP8266 ESP-01]
    H --> I[Wi-Fi Network]
    I --> J[ThingSpeak Cloud]
    J --> K[Progressive Web App]
    K --> L[Mobile Phone]
    K --> M[Web Browser]
```

### 4. Hardware Layer

The Arduino Uno collects raw analog measurements
from the MQ-135 sensor and digital sound events
from the LM393 sensor.

Local monitoring is provided through an OLED display,
three status LEDs and a passive buzzer.

### 5. Communication Layer

The Arduino Uno sends sensor data to the computer
through USB serial communication.

The Python serial bridge processes incoming data
and communicates with the ESP8266 ESP-01 module.

The ESP8266 transfers monitoring data to ThingSpeak
through a Wi-Fi connection.

### 6. Cloud Layer

ThingSpeak stores environmental monitoring data
using three fields:

| Field | Description |
|---|---|
| Field 1 | Raw air sensor ADC value |
| Field 2 | Sound detection status |
| Field 3 | Alarm level |

### 7. Application Layer

The Progressive Web App retrieves monitoring data
from ThingSpeak and presents it through a
mobile-friendly dashboard.

Main features:

- Air sensor monitoring
- Historical data visualization
- Sound event detection
- Alarm status monitoring
- Mobile installation support
- Last available data display

### 8. Alarm Management

| Level | Status | Indicator |
|---|---|---|
| 0 | Normal | Green LED |
| 1 | Sound Detected | Yellow LED |
| 2 | Air Sensor Alert | Red LED and Buzzer |

Air sensor alerts have priority over sound alerts.

Experimental air alert threshold: 250 ADC.
Experimental recovery threshold: 240 ADC.

### 9. Security

- ThingSpeak channel access is restricted.
- API keys must not be committed to GitHub.
- Wi-Fi credentials must remain private.
- Sensitive configuration must be stored separately.

### 10. System Limitations

The current cloud communication architecture
requires a computer running the Python serial bridge.

Local Arduino monitoring can operate without
an active internet connection.

The MQ-135 measurements are raw ADC values,
not calibrated pollutant concentrations.

The LM393 detects sound events rather than
calibrated decibel measurements.

### 11. Technologies

- Arduino Uno
- Arduino C/C++
- Python
- PySerial
- ESP8266
- ThingSpeak
- HTML5
- CSS3
- JavaScript
- Progressive Web App
- GitHub Pages

### 12. Project Links

GitHub Organization:
https://github.com/p14-smart-monitor

Live Application:
https://p14-smart-monitor.github.io/
