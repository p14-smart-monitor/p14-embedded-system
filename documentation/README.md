
# P14 Smart Air and Noise Monitoring

![Arduino](https://img.shields.io/badge/Arduino-Uno-00979D?logo=arduino)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python)
![IoT](https://img.shields.io/badge/IoT-ESP8266-orange)
![Cloud](https://img.shields.io/badge/Cloud-ThingSpeak-blue)
![Platform](https://img.shields.io/badge/Platform-PWA-purple)
![Status](https://img.shields.io/badge/Status-Working_Prototype-green)
![Year](https://img.shields.io/badge/Year-2026-lightgrey)

## Project Information

| Information | Details |
|---|---|
| Project Name | Smart Air and Noise Monitoring |
| Project Code | P14 |
| Group | 25 |
| University | Istanbul Okan University |
| Academic Year | 2026 |
| Project Type | Multidisciplinary Engineering Design |
| Development Status | Working Prototype |

## Project Overview

P14 Smart Air and Noise Monitoring is an IoT-based
environmental monitoring prototype developed as a
multidisciplinary engineering design project at
Istanbul Okan University.

The system combines embedded hardware, environmental
sensors, serial communication, cloud data storage
and a mobile-friendly Progressive Web App.

The main objective is to develop an affordable,
accessible and user-friendly environmental monitoring
solution for educational and experimental purposes.

## Project Objectives

- Monitor raw air sensor measurements.
- Detect environmental sound events.
- Provide local visual and audible alerts.
- Transfer monitoring data to a cloud platform.
- Visualize monitoring data through a mobile application.
- Develop a low-cost IoT monitoring prototype.
- Support multidisciplinary engineering collaboration.

## Key Features

- Real-time local sensor monitoring
- OLED information display
- Three-level alarm system
- LED status indicators
- Audible air sensor alerts
- ESP8266 wireless communication
- Python-based serial communication bridge
- ThingSpeak cloud integration
- Historical data visualization
- Progressive Web App support
- Mobile-friendly dashboard

## System Architecture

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

## Hardware Components

| Component | Function |
|---|---|
| Arduino Uno | Main microcontroller |
| MQ-135 | Raw air sensor monitoring |
| LM393 | Sound event detection |
| ESP8266 ESP-01 | Wireless communication |
| SSD1306 OLED | Local information display |
| Green LED | Normal status indicator |
| Yellow LED | Sound event indicator |
| Red LED | Air sensor alert indicator |
| Passive Buzzer | Audible alert |
| Breadboard | Circuit assembly |
| Resistors | Current protection |
| Jumper Wires | Electrical connections |

## Wiring Diagram

![P14 Wiring Diagram](hardware/Wiring_Diagram.png)

## Arduino Pin Configuration

| Component | Arduino Pin |
|---|---|
| MQ-135 Analog Output | A0 |
| LM393 Digital Output | D3 |
| Passive Buzzer | D6 |
| Green LED | D8 |
| Yellow LED | D9 |
| Red LED | D10 |
| OLED SDA | A4 |
| OLED SCL | A5 |

## Alarm Management

| Level | Status | Visual Indicator | Audible Alert |
|---|---|---|---|
| 0 | Normal | Green LED | No |
| 1 | Sound Detected | Yellow LED | No |
| 2 | Air Sensor Alert | Red LED | Yes |

Air sensor alerts have priority over sound alerts.

### Experimental Thresholds

- Air alert threshold: 250 ADC
- Air recovery threshold: 240 ADC
- Sound detection: Digital 0 or 1

These thresholds are experimental software values,
not certified environmental safety limits.

## Software Technologies

| Technology | Purpose |
|---|---|
| Arduino C/C++ | Embedded programming |
| Python | Serial communication bridge |
| PySerial | USB serial communication |
| ESP8266 AT Commands | Wireless communication |
| ThingSpeak | Cloud data storage |
| HTML5 | Web application structure |
| CSS3 | User interface design |
| JavaScript | Dashboard functionality |
| GitHub Pages | Web application hosting |
| Mermaid | Technical architecture diagrams |

## Repository Structure

```text
p14-embedded-system/
|
|-- arduino/
|   `-- P14_Smart_Air_Noise_Monitoring.ino
|
|-- python/
|   |-- p14_canli_veri.py
|   `-- requirements.txt
|
|-- hardware/
|   |-- Components_List.md
|   `-- Wiring_Diagram.png
|
|-- documentation/
|   |-- System_Architecture.md
|   `-- Test_Results.md
|
|-- README.md
`-- .gitignore
```

## Installation and Configuration

### 1. Arduino Environment

Install Arduino IDE.

Required Arduino libraries:

- Adafruit GFX Library
- Adafruit SSD1306

Connect the Arduino Uno to the computer.

Open the Arduino source file, select the correct
board and serial port, and upload the program.

### 2. Python Environment

Install Python 3.

Navigate to the Python directory:

```bash
cd python
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Communication Configuration

Connect the Arduino Uno and ESP8266 USB adapter
to separate USB ports on the computer.

Configure the serial port values according to
the computer's assigned COM ports.

Default development configuration:

| Device | Port | Baud Rate |
|---|---|---|
| Arduino Uno | COM10 | 9600 |
| ESP8266 | COM9 | 115200 |

Serial port assignments may vary between computers.

Configure the ThingSpeak Write API key and
Wi-Fi connection using private configuration.

Never publish API keys or Wi-Fi passwords.

### 4. Running the System

Close the Arduino IDE Serial Monitor before
starting the Python communication bridge.

Run the Python application:

```bash
python p14_canli_veri.py
```

Keep the computer and Python communication
bridge running for continuous cloud updates.

## ThingSpeak Cloud Integration

The system uses three ThingSpeak data fields.

| Field | Parameter |
|---|---|
| Field 1 | Raw Air Sensor ADC Value |
| Field 2 | Sound Detection Status |
| Field 3 | Alarm Level |

## Mobile Application

The P14 dashboard is available as a
Progressive Web App.

[Open Live Application](https://p14-smart-monitor.github.io/)

The application supports mobile-friendly
monitoring and home screen installation.

Cloud data access requires valid ThingSpeak
channel configuration and read credentials.

## Testing and Validation

Initial functional tests include:

- Arduino program execution
- MQ-135 sensor data collection
- LM393 sound event detection
- OLED display functionality
- LED status indicators
- Buzzer functionality
- USB serial communication
- ESP8266 communication
- Wi-Fi connectivity
- ThingSpeak data transmission
- Mobile application deployment

Detailed results and pending validation
requirements are available in the test report.

[View Test Results](documentation/Test_Results.md)

## Technical Documentation

- [Hardware Components](hardware/Components_List.md)
- [Wiring Diagram](hardware/Wiring_Diagram.png)
- [System Architecture](documentation/System_Architecture.md)
- [Testing and Validation](documentation/Test_Results.md)

## Sustainable Development Goals

The project is aligned with the following
United Nations Sustainable Development Goals:

### SDG 3 - Good Health and Well-Being

Promoting awareness of environmental conditions
through accessible monitoring technologies.

### SDG 11 - Sustainable Cities and Communities

Exploring affordable environmental monitoring
solutions for smarter communities.

### SDG 13 - Climate Action

Supporting environmental awareness and
data-driven educational initiatives.

## Security and Privacy

- API credentials must remain private.
- Wi-Fi passwords must not be committed.
- ThingSpeak channel access is restricted.
- Sensitive configuration must be stored separately.
- Repository access is managed by the project team.

## System Limitations

- MQ-135 readings are raw ADC measurements,
  not calibrated pollutant concentrations.
- LM393 detects sound events rather than
  calibrated sound pressure levels.
- Cloud communication currently requires
  a computer running the Python serial bridge.
- Long-term stability and quantitative accuracy
  require further validation.
- The prototype is not a certified environmental
  safety or medical monitoring device.

## Future Improvements

- Independent wireless communication
- Sensor calibration
- Quantitative sound level measurements
- Improved power management
- Automatic communication recovery
- Long-term performance evaluation
- Additional environmental sensors
- Enhanced mobile dashboard functionality

## Development Team

P14 Smart Air and Noise Monitoring is developed
by Group 25 as a multidisciplinary engineering
design project at Istanbul Okan University.

## Project Links

- [GitHub Organization](https://github.com/p14-smart-monitor)
- [Live Mobile Application](https://p14-smart-monitor.github.io/)
- [Web Application Repository](https://github.com/p14-smart-monitor/p14-smart-monitor.github.io)

---

**P14 Smart Air and Noise Monitoring**

Istanbul Okan University | Group 25 | 2026
