# 🌿 IoT-Based Air Quality & Pollution Monitoring Dashboard

An end-to-end IoT project that measures, classifies, alerts on, and visualises air pollution levels using real ESP32 hardware **or** a fully offline Python simulation — no hardware required to run the demo.

---

## 📋 Table of Contents
- [Problem Statement](#-problem-statement)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Folder Structure](#-folder-structure)
- [Sensors & Components](#-sensors--components)
- [Setup & Execution](#-setup--execution)
- [Dashboard Preview](#-dashboard-preview)
- [Sample Output](#-sample-output)
- [Future Improvements](#-future-improvements)
- [Interview Q&A](#-interview-qa)
- [Learning Outcomes](#-learning-outcomes)

---

## 🚩 Problem Statement

Manual air quality inspection is slow, expensive, and localised. IoT-based real-time monitoring can provide continuous, wide-area pollution data to citizens, governments, and industries — enabling faster response to hazardous events.

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Microcontroller | ESP32 Dev Module |
| Sensors | MQ-135, DHT22, SDS011 |
| Connectivity | Wi-Fi + MQTT (HiveMQ) |
| Dashboard | Node-RED / Standalone HTML |
| Simulation | Python 3 |
| Visualisation | Matplotlib |
| Data Logging | CSV + TXT |
| Cloud | ThingSpeak (optional) |

---

## 🏗 Architecture

```
Sensors (MQ-135 / DHT22 / SDS011)
         ↓
  ESP32 Microcontroller
  (AQI calc · threshold check · LED/buzzer)
         ↓
   MQTT Broker (HiveMQ)
         ↓
   Node-RED Dashboard
   (gauges · charts · alerts)
         ↓
  Users / Email / Telegram Alert
```

---

## 📁 Folder Structure

```
IoT-Air-Quality-Pollution-Monitoring-Dashboard/
│
├── arduino_code/
│   └── air_quality_monitor.ino   # ESP32 firmware
│
├── python_simulation/
│   ├── sensor_simulator.py       # Virtual sensor data generator
│   ├── aqi_calculator.py         # US EPA AQI formula
│   ├── alert_engine.py           # Threshold-based alert logic
│   ├── data_logger.py            # CSV + TXT logging
│   └── visualizer.py             # Matplotlib dashboard charts
│
├── dashboard/
│   ├── web_dashboard.html        # Standalone browser dashboard
│   └── node_red_flow.json        # Import into Node-RED
│
├── data/
│   ├── air_quality_log.csv       # Generated sensor log
│   └── air_quality_log.txt       # Human-readable log
│
├── outputs/
│   └── dashboard.png             # Generated chart dashboard
│
├── images/                       # Screenshots for README/LinkedIn
├── circuit_diagram/              # Wiring notes / Fritzing files
├── reports/                      # Final project reports
├── docs/                         # Additional documentation
│
├── main.py                       # ← Run this to start simulation
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔧 Sensors & Components

| Component | Purpose | Pin |
|-----------|---------|-----|
| ESP32 Dev Module | Wi-Fi + processing | — |
| MQ-135 | CO₂, NH₃, NOₓ, Benzene | GPIO 34 (ADC) |
| DHT22 | Temperature & Humidity | GPIO 4 |
| SDS011 | PM2.5 & PM10 particles | UART2 RX=16, TX=17 |
| Green LED | Good / Moderate air | GPIO 25 |
| Red LED | Poor / Hazardous air | GPIO 26 |
| Buzzer | Hazardous alert alarm | GPIO 27 |
| 10 kΩ resistor | DHT22 pull-up | — |

---

## 🚀 Setup & Execution

### 1 — Clone the repository
```bash
git clone https://github.com/<your-username>/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
```

### 2 — Install Python dependencies
```bash
pip install -r requirements.txt
```

### 3 — Run the Python simulation
```bash
python main.py
```
This will:
- Print 20 sensor readings to the terminal
- Generate `data/air_quality_log.csv` and `data/air_quality_log.txt`
- Save `outputs/dashboard.png` (6-panel chart)

### 4 — Open the web dashboard
Open `dashboard/web_dashboard.html` directly in any browser — no server needed.

### 5 — Flash ESP32 (hardware path)
1. Open `arduino_code/air_quality_monitor.ino` in Arduino IDE.
2. Install libraries: **PubSubClient**, **DHT sensor library**, **Adafruit Unified Sensor**.
3. Set your `WIFI_SSID` and `WIFI_PASSWORD`.
4. Select board: **ESP32 Dev Module** → Upload.

---

## 📊 Dashboard Preview

After running `python main.py`, open `outputs/dashboard.png`:

- AQI bar chart with colour bands
- PM2.5 & PM10 line chart with WHO limit line
- Gas index with warning/critical markers
- Temperature & Humidity dual-axis chart
- Pollution category distribution
- Alert timeline

---

## 📄 Sample Output

```
[2025-08-01 10:32:01] Cycle 01 | Scenario: Good       | Gas:  72 | PM2.5:  8.3 µg/m³ | Temp: 25.1°C | Hum: 48.0% | AQI:  34 (Good)
[2025-08-01 10:32:01] Cycle 02 | Scenario: Moderate   | Gas: 152 | PM2.5: 22.4 µg/m³ | Temp: 31.6°C | Hum: 60.2% | AQI:  77 (Moderate)
[2025-08-01 10:32:02] Cycle 03 | Scenario: Poor       | Gas: 230 | PM2.5: 48.7 µg/m³ | Temp: 35.8°C | Hum: 73.0% | AQI: 136 (Unhealthy for Sensitive Groups)
         ⚠️  ALERT → 🟡 WARNING: Gas index 230 — poor air quality. | 🟡 WARNING: PM2.5 = 48.7 µg/m³
[2025-08-01 10:32:02] Cycle 04 | Scenario: Hazardous  | Gas: 360 | PM2.5: 95.2 µg/m³ | Temp: 40.3°C | Hum: 82.0% | AQI: 171 (Unhealthy)
         ⚠️  ALERT → 🔴 CRITICAL: Gas index 360 — hazardous air detected! | 🔴 CRITICAL: PM2.5 = 95.2 µg/m³
```

---

## 🔮 Future Improvements

- [ ] GPS-tagged multi-node city pollution map
- [ ] Mobile app alerts (Telegram / WhatsApp bot)
- [ ] TinyML pollution trend forecasting on ESP32
- [ ] Solar-powered outdoor enclosure
- [ ] OLED display for on-device AQI readout
- [ ] PDF report auto-generation

---

## 🎤 Interview Q&A

**Q: Explain your project.**
> I built an IoT-based air quality monitoring system that collects pollution readings from MQ-135 (gas), SDS011 (PM2.5/PM10), and DHT22 (temp/humidity) sensors on an ESP32. The device calculates AQI, classifies air quality into Good/Moderate/Poor/Hazardous, triggers LED and buzzer alerts, and publishes data to an MQTT broker for live dashboard visualisation. A Python simulation runs the same logic offline for testing and proof-of-work.

---

## 🎓 Learning Outcomes

- IoT sensor integration and ADC reading
- MQTT publish/subscribe protocol
- US EPA AQI calculation algorithm
- Python data simulation and modular code design
- Matplotlib multi-panel dashboard creation
- Git workflow and GitHub documentation
- Node-RED visual dashboard design
- Cloud data integration (ThingSpeak / MQTT)

---

*Built with ❤️ for IoT learning — suitable for placement portfolios, LinkedIn posts, and course submissions.*