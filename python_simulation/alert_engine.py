"""
alert_engine.py
---------------
Checks sensor values against thresholds and returns an
alert message when limits are exceeded.

Thresholds (configurable):
  - gas_index  > 250  → High gas / CO₂ alert
  - pm25       > 55   → Unhealthy PM2.5 alert
  - pm25       > 150  → Hazardous PM2.5 alert
"""

# --------------- configurable thresholds ---------------
THRESHOLDS = {
    "gas_index_warning":   200,
    "gas_index_critical":  280,
    "pm25_warning":         35.5,
    "pm25_critical":        55.5,
    "pm25_hazardous":      150.5,
}
# -------------------------------------------------------


def check_alert(gas_index: int, pm25: float) -> str:
    """
    Evaluate sensor readings against thresholds.
    Returns an alert string, or empty string if all is fine.
    """
    messages = []

    if gas_index >= THRESHOLDS["gas_index_critical"]:
        messages.append(f"🔴 CRITICAL: Gas index {gas_index} — hazardous air detected!")
    elif gas_index >= THRESHOLDS["gas_index_warning"]:
        messages.append(f"🟡 WARNING: Gas index {gas_index} — poor air quality.")

    if pm25 >= THRESHOLDS["pm25_hazardous"]:
        messages.append(f"⚫ HAZARDOUS: PM2.5 = {pm25} µg/m³ — evacuate / wear mask!")
    elif pm25 >= THRESHOLDS["pm25_critical"]:
        messages.append(f"🔴 CRITICAL: PM2.5 = {pm25} µg/m³ — unhealthy for all groups.")
    elif pm25 >= THRESHOLDS["pm25_warning"]:
        messages.append(f"🟡 WARNING: PM2.5 = {pm25} µg/m³ — unhealthy for sensitive groups.")

    return " | ".join(messages)