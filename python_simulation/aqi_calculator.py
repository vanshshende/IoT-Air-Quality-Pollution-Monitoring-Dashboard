"""
aqi_calculator.py
-----------------
Calculates AQI from PM2.5 concentration using the standard
US EPA breakpoint formula:

  AQI = ((Ihi - Ilo) / (Clo - Chi)) * (C - Clo) + Ilo

  where C is the measured concentration and I/C are breakpoint pairs.
"""

# EPA PM2.5 breakpoint table: (C_low, C_high, I_low, I_high)
PM25_BREAKPOINTS = [
    (0.0,  12.0,   0,  50),
    (12.1, 35.4,  51, 100),
    (35.5, 55.4, 101, 150),
    (55.5, 150.4,151, 200),
    (150.5,250.4,201, 300),
    (250.5,500.4,301, 500),
]


def calculate_aqi(pm25: float) -> int:
    """Return integer AQI for a given PM2.5 concentration (µg/m³)."""
    pm25 = round(pm25, 1)
    for c_lo, c_hi, i_lo, i_hi in PM25_BREAKPOINTS:
        if c_lo <= pm25 <= c_hi:
            aqi = ((i_hi - i_lo) / (c_hi - c_lo)) * (pm25 - c_lo) + i_lo
            return int(round(aqi))
    # Beyond the table → cap at 500
    return 500


def classify_aqi(aqi: int) -> str:
    """Return human-readable AQI category."""
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"