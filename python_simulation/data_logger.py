"""
data_logger.py
--------------
Appends each sensor reading to:
  - data/air_quality_log.csv   (structured data)
  - data/air_quality_log.txt   (human-readable log)
"""

import csv
import os

CSV_PATH = os.path.join("data", "air_quality_log.csv")
TXT_PATH = os.path.join("data", "air_quality_log.txt")

CSV_HEADERS = [
    "timestamp", "scenario", "gas_index",
    "pm25", "pm10", "temperature", "humidity",
    "aqi", "category", "alert",
]


def _ensure_csv_header():
    """Write the CSV header row if the file does not yet exist."""
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
            writer.writeheader()


def log_reading(record: dict):
    """Append one reading record to both log files."""
    _ensure_csv_header()

    # CSV
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
        writer.writerow({k: record.get(k, "") for k in CSV_HEADERS})

    # Plain-text log
    os.makedirs("data", exist_ok=True)
    with open(TXT_PATH, "a", encoding="utf-8") as f:
        alert_str = f" | ALERT: {record['alert']}" if record.get("alert") else ""
        f.write(
            f"[{record['timestamp']}] "
            f"Scenario={record['scenario']} | "
            f"Gas={record['gas_index']} | "
            f"PM2.5={record['pm25']} µg/m³ | "
            f"PM10={record['pm10']} µg/m³ | "
            f"Temp={record['temperature']}°C | "
            f"Hum={record['humidity']}% | "
            f"AQI={record['aqi']} ({record['category']})"
            f"{alert_str}\n"
        )