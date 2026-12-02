
# P14 Smart Air and Noise Monitoring
## System Testing and Validation Report

### 1. Project Information

- University: Istanbul Okan University
- Project Code: P14
- Group: 25
- Year: 2026
- Project Type: Multidisciplinary Engineering Design

### 2. Testing Objectives

The objective of system testing is to evaluate
the functionality of the hardware, embedded software,
serial communication, cloud integration and mobile
application components.

### 3. Testing Environment

- Arduino Uno
- MQ-135 Air Sensor
- LM393 Sound Sensor
- SSD1306 OLED Display
- LED Indicators
- Passive Buzzer
- ESP8266 ESP-01
- Python Serial Bridge
- ThingSpeak Cloud Platform
- Progressive Web App
- Windows Computer
- iPhone 14 Pro

### 4. Hardware Test Results

| ID | Component | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Arduino Uno | Successful program execution | Program executed | PASS |
| T02 | MQ-135 | Raw analog sensor readings | ADC values received | PASS |
| T03 | LM393 | Digital sound detection | Sound events detected | PASS |
| T04 | OLED | Display sensor and alarm information | Information displayed | PASS |
| T05 | Green LED | Activate during normal conditions | LED activated | PASS |
| T06 | Yellow LED | Activate during sound detection | LED activated | PASS |
| T07 | Red LED | Activate during air sensor alert | LED activated | PASS |
| T08 | Buzzer | Audible air sensor alert | Audible alert generated | PASS |

### 5. Communication Test Results

| ID | Test | Observed Result | Status |
|---|---|---|---|
| T09 | Arduino USB Serial | Sensor data received | PASS |
| T10 | Python Serial Bridge | Serial data processed | PASS |
| T11 | ESP8266 AT Communication | Module responded | PASS |
| T12 | Wi-Fi Connection | Connection established | PASS |
| T13 | ThingSpeak Data Upload | Data received by cloud | PASS |

### 6. Cloud Integration Tests

| Field | Parameter | Observed Values | Status |
|---|---|---|---|
| Field 1 | Air Sensor | Raw ADC readings | PASS |
| Field 2 | Sound Detection | 0 and 1 | PASS |
| Field 3 | Alarm Level | 0, 1 and 2 | PASS |

### 7. Alarm Scenario Tests

#### Scenario A: Normal Operation

Expected behavior:

- Green LED activated.
- No active alarm.
- Alarm level equals 0.

Observed result:

Normal status was displayed successfully.

Status: PASS

#### Scenario B: Sound Detection

Expected behavior:

- Yellow LED activated.
- Sound event detected.
- Alarm level equals 1.

Observed result:

Sound detection was indicated locally and
recorded on the ThingSpeak platform.

Status: PASS

#### Scenario C: Air Sensor Alert

Expected behavior:

- Red LED activated.
- Buzzer activated.
- Alarm level equals 2.

Testing method:

The experimental software threshold was
temporarily reduced to simulate an alert
without introducing hazardous substances.

Observed result:

The red LED and buzzer were activated,
and the alert was recorded on ThingSpeak.

Status: PASS

### 8. Mobile Application Tests

| ID | Test | Status |
|---|---|---|
| T14 | Web application accessibility | PASS |
| T15 | Original PWA installation on iPhone | PASS |
| T16 | Organization GitHub Pages deployment | PASS |
| T17 | Live data verification on new deployment | PENDING |
| T18 | Offline data display verification | PENDING |

### 9. Experimental Threshold Configuration

| Parameter | Value |
|---|---|
| Air Alert Threshold | 250 ADC |
| Air Alert Recovery Threshold | 240 ADC |
| Sound Detection | Digital 0 or 1 |
| Normal Alarm Level | 0 |
| Sound Alarm Level | 1 |
| Air Sensor Alarm Level | 2 |

### 10. Additional Validation Requirements

| Test | Status |
|---|---|
| Long-term system stability | PENDING |
| Sensor calibration | PENDING |
| Cloud communication latency measurement | PENDING |
| Wi-Fi disconnection and recovery | PENDING |
| Simultaneous alarm priority verification | PENDING |

### 11. Testing Limitations

The MQ-135 sensor provides raw ADC measurements
rather than calibrated pollutant concentrations.

The LM393 sound sensor detects digital sound
events rather than calibrated decibel values.

The air alert test validates software and
hardware alarm functionality, not actual
hazardous air concentration detection.

The current cloud communication system requires
a computer running the Python serial bridge.

Quantitative accuracy, latency and long-term
reliability measurements have not yet been
documented.

### 12. Conclusion

The initial functional tests demonstrate that
the P14 prototype can collect sensor data,
provide local visual and audible alerts,
and transfer monitoring information to
the ThingSpeak cloud platform.

The mobile application has been deployed
through GitHub Pages.

Further testing is required to establish
measurement accuracy, communication reliability
and long-term system performance.

### 13. Project Links

GitHub Organization:
https://github.com/p14-smart-monitor

Live Application:
https://p14-smart-monitor.github.io/
