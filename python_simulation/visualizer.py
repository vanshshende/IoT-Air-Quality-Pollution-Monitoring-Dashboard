"""
visualizer.py
-------------
Generates a multi-panel dashboard PNG from the simulation readings.

Panels:
  1. AQI over time
  2. PM2.5 and PM10 over time
  3. Gas index over time
  4. Temperature & Humidity over time
  5. Pollution category distribution (bar chart)
  6. Alert count summary
"""

import os
import matplotlib
matplotlib.use("Agg")          # headless / no display needed
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from collections import Counter

OUTPUT_DIR = "outputs"

# AQI colour bands
AQI_COLORS = {
    "Good":                               "#00e400",
    "Moderate":                           "#ffff00",
    "Unhealthy for Sensitive Groups":     "#ff7e00",
    "Unhealthy":                          "#ff0000",
    "Very Unhealthy":                     "#8f3f97",
    "Hazardous":                          "#7e0023",
}


def _color_for_aqi(aqi: int) -> str:
    if aqi <= 50:   return AQI_COLORS["Good"]
    if aqi <= 100:  return AQI_COLORS["Moderate"]
    if aqi <= 150:  return AQI_COLORS["Unhealthy for Sensitive Groups"]
    if aqi <= 200:  return AQI_COLORS["Unhealthy"]
    if aqi <= 300:  return AQI_COLORS["Very Unhealthy"]
    return AQI_COLORS["Hazardous"]


def generate_dashboard(readings: list):
    """Build and save the 6-panel dashboard PNG."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    timestamps  = [r["timestamp"].split(" ")[1] for r in readings]  # HH:MM:SS
    aqis        = [r["aqi"]         for r in readings]
    pm25s       = [r["pm25"]        for r in readings]
    pm10s       = [r["pm10"]        for r in readings]
    gases       = [r["gas_index"]   for r in readings]
    temps       = [r["temperature"] for r in readings]
    hums        = [r["humidity"]    for r in readings]
    categories  = [r["category"]    for r in readings]
    alerts      = [1 if r["alert"] else 0 for r in readings]

    fig, axes = plt.subplots(3, 2, figsize=(16, 14))
    fig.suptitle(
        "IoT Air Quality & Pollution Monitoring Dashboard",
        fontsize=18, fontweight="bold", y=0.98
    )
    fig.patch.set_facecolor("#1a1a2e")
    for ax in axes.flat:
        ax.set_facecolor("#16213e")
        ax.tick_params(colors="white", labelsize=8)
        ax.xaxis.label.set_color("white")
        ax.yaxis.label.set_color("white")
        ax.title.set_color("white")
        for spine in ax.spines.values():
            spine.set_edgecolor("#444")

    x = range(len(readings))

    # ── Panel 1: AQI over time ──────────────────────────────────────────
    ax1 = axes[0, 0]
    bar_colors = [_color_for_aqi(a) for a in aqis]
    ax1.bar(x, aqis, color=bar_colors, edgecolor="none")
    ax1.axhline(50,  color="#00e400", linestyle="--", linewidth=0.8, alpha=0.6, label="Good (50)")
    ax1.axhline(100, color="#ffff00", linestyle="--", linewidth=0.8, alpha=0.6, label="Moderate (100)")
    ax1.axhline(200, color="#ff0000", linestyle="--", linewidth=0.8, alpha=0.6, label="Unhealthy (200)")
    ax1.set_title("Air Quality Index (AQI) Over Time")
    ax1.set_ylabel("AQI Value")
    ax1.set_xticks(list(x)[::4])
    ax1.set_xticklabels([timestamps[i] for i in range(0, len(timestamps), 4)], rotation=30, ha="right")
    ax1.legend(fontsize=7, facecolor="#16213e", labelcolor="white")

    # ── Panel 2: PM2.5 and PM10 ─────────────────────────────────────────
    ax2 = axes[0, 1]
    ax2.plot(x, pm25s, color="#ff6b6b", linewidth=2, marker="o", markersize=4, label="PM2.5")
    ax2.plot(x, pm10s, color="#ffa62b", linewidth=2, marker="s", markersize=4, label="PM10")
    ax2.axhline(35.4,  color="#ff6b6b", linestyle=":", linewidth=0.8, alpha=0.6, label="PM2.5 WHO limit (35.4)")
    ax2.fill_between(x, pm25s, alpha=0.15, color="#ff6b6b")
    ax2.set_title("PM2.5 & PM10 Particulate Matter (µg/m³)")
    ax2.set_ylabel("Concentration (µg/m³)")
    ax2.set_xticks(list(x)[::4])
    ax2.set_xticklabels([timestamps[i] for i in range(0, len(timestamps), 4)], rotation=30, ha="right")
    ax2.legend(fontsize=7, facecolor="#16213e", labelcolor="white")

    # ── Panel 3: Gas index ──────────────────────────────────────────────
    ax3 = axes[1, 0]
    ax3.plot(x, gases, color="#4ecdc4", linewidth=2, marker="D", markersize=4)
    ax3.fill_between(x, gases, alpha=0.2, color="#4ecdc4")
    ax3.axhline(200, color="#ffff00", linestyle="--", linewidth=0.8, alpha=0.7, label="Warning (200)")
    ax3.axhline(280, color="#ff0000", linestyle="--", linewidth=0.8, alpha=0.7, label="Critical (280)")
    ax3.set_title("MQ-135 Gas Index (Analog Value)")
    ax3.set_ylabel("Gas Index (0–500)")
    ax3.set_xticks(list(x)[::4])
    ax3.set_xticklabels([timestamps[i] for i in range(0, len(timestamps), 4)], rotation=30, ha="right")
    ax3.legend(fontsize=7, facecolor="#16213e", labelcolor="white")

    # ── Panel 4: Temperature & Humidity ─────────────────────────────────
    ax4 = axes[1, 1]
    ax4b = ax4.twinx()
    l1, = ax4.plot(x, temps, color="#ff9f43", linewidth=2, marker="^", markersize=4, label="Temperature °C")
    l2, = ax4b.plot(x, hums, color="#54a0ff", linewidth=2, marker="v", markersize=4, label="Humidity %")
    ax4.set_title("Temperature (°C) & Humidity (%)")
    ax4.set_ylabel("Temperature (°C)", color="#ff9f43")
    ax4b.set_ylabel("Humidity (%)", color="#54a0ff")
    ax4b.tick_params(colors="white", labelsize=8)
    ax4b.set_facecolor("#16213e")
    for spine in ax4b.spines.values():
        spine.set_edgecolor("#444")
    ax4.set_xticks(list(x)[::4])
    ax4.set_xticklabels([timestamps[i] for i in range(0, len(timestamps), 4)], rotation=30, ha="right")
    ax4.legend(handles=[l1, l2], fontsize=7, facecolor="#16213e", labelcolor="white")

    # ── Panel 5: Category distribution ──────────────────────────────────
    ax5 = axes[2, 0]
    cat_counts = Counter(categories)
    cat_labels = list(cat_counts.keys())
    cat_vals   = list(cat_counts.values())
    cat_colors = [AQI_COLORS.get(c, "#aaa") for c in cat_labels]
    bars = ax5.bar(cat_labels, cat_vals, color=cat_colors, edgecolor="none")
    for bar, val in zip(bars, cat_vals):
        ax5.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.2,
            str(val), ha="center", va="bottom", color="white", fontsize=9
        )
    ax5.set_title("Pollution Category Distribution")
    ax5.set_ylabel("Count")
    ax5.set_xticks(range(len(cat_labels)))
    ax5.set_xticklabels(cat_labels, rotation=20, ha="right", fontsize=8)

    # ── Panel 6: Alert timeline ──────────────────────────────────────────
    ax6 = axes[2, 1]
    ax6.bar(x, alerts, color=["#ff4757" if a else "#2ed573" for a in alerts], edgecolor="none")
    ax6.set_title("Alert Timeline (1 = Alert Triggered)")
    ax6.set_ylabel("Alert Status")
    ax6.set_yticks([0, 1])
    ax6.set_yticklabels(["Normal", "ALERT"])
    ax6.set_xticks(list(x)[::4])
    ax6.set_xticklabels([timestamps[i] for i in range(0, len(timestamps), 4)], rotation=30, ha="right")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    output_path = os.path.join(OUTPUT_DIR, "dashboard.png")
    plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"   ✅ Dashboard saved → {output_path}")