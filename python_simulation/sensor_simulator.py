"""
sensor_simulator.py
-------------------
Simulates air quality sensor readings for:
  - MQ-135  → gas / CO₂ index (0–500 analog range)
  - DHT22   → temperature (°C) and humidity (%)
  - PM2.5   → particulate matter (µg/m³)
  - PM10    → particulate matter (µg/m³)

Generates four scenario types to mimic real field conditions:
  Good  | Moderate | Poor | Hazardous
"""

import random
import time
from datetime import datetime
from python_simulation.aqi_calculator import calculate_aqi, classify_aqi
from python_simulation.alert_engine import check_alert
from python_simulation.data_logger import log_reading
from python_simulation.visualizer import generate_dashboard

SCENARIOS = ["Good", "Moderate", "Poor", "Hazardous"]


def simulate_sensors(scenario: str) -> dict:
    """Return a dict of simulated sensor values for a given scenario."""
    if scenario == "Good":
        return {
            "gas_index": random.randint(50, 100),
            "pm25": round(random.uniform(0, 12), 1),
            "pm10": round(random.uniform(0, 20), 1),
            "temperature": round(random.uniform(22, 28), 1),
            "humidity": round(random.uniform(40, 60), 1),
        }
    elif scenario == "Moderate":
        return {
            "gas_index": random.randint(100, 180),
            "pm25": round(random.uniform(12, 35), 1),
            "pm10": round(random.uniform(20, 54), 1),
            "temperature": round(random.uniform(28, 35), 1),
            "humidity": round(random.uniform(55, 70), 1),
        }
    elif scenario == "Poor":
        return {
            "gas_index": random.randint(180, 280),
            "pm25": round(random.uniform(35, 75), 1),
            "pm10": round(random.uniform(54, 150), 1),
            "temperature": round(random.uniform(30, 38), 1),
            "humidity": round(random.uniform(65, 80), 1),
        }
    else:  # Hazardous
        return {
            "gas_index": random.randint(280, 500),
            "pm25": round(random.uniform(75, 200), 1),
            "pm10": round(random.uniform(150, 350), 1),
            "temperature": round(random.uniform(35, 45), 1),
            "humidity": round(random.uniform(75, 95), 1),
        }


def run_simulation(cycles: int = 20):
    """Run the full sensor-simulation pipeline for `cycles` readings."""
    print(f"\n🚀 Starting simulation — {cycles} sensor cycles\n")
    readings = []

    for i in range(cycles):
        # Cycle through scenarios for variety
        scenario = SCENARIOS[i % len(SCENARIOS)]
        sensors = simulate_sensors(scenario)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # AQI calculation
        aqi = calculate_aqi(sensors["pm25"])
        category = classify_aqi(aqi)

        # Alert check
        alert_msg = check_alert(sensors["gas_index"], sensors["pm25"])

        # Build full reading record
        record = {
            "timestamp": timestamp,
            "scenario": scenario,
            "gas_index": sensors["gas_index"],
            "pm25": sensors["pm25"],
            "pm10": sensors["pm10"],
            "temperature": sensors["temperature"],
            "humidity": sensors["humidity"],
            "aqi": aqi,
            "category": category,
            "alert": alert_msg,
        }
        readings.append(record)

        # Console output
        print(
            f"[{timestamp}] Cycle {i+1:02d} | Scenario: {scenario:<10} | "
            f"Gas: {sensors['gas_index']:>3} | PM2.5: {sensors['pm25']:>5} µg/m³ | "
            f"Temp: {sensors['temperature']}°C | Hum: {sensors['humidity']}% | "
            f"AQI: {aqi:>3} ({category})"
        )
        if alert_msg:
            print(f"         ⚠️  ALERT → {alert_msg}")

        log_reading(record)
        time.sleep(0.1)  # tiny delay to stagger timestamps

    print("\n📊 Generating dashboard charts …")
    generate_dashboard(readings)
    return readings