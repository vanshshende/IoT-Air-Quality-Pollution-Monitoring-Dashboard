"""
IoT-Based Air Quality & Pollution Monitoring Dashboard
=======================================================
Main Entry Point — runs the full simulation pipeline:
  1. Simulate sensor readings
  2. Calculate AQI
  3. Detect alerts
  4. Log data to CSV
  5. Generate visualisation / dashboard charts

Run:  python main.py
"""

from python_simulation.sensor_simulator import run_simulation

if __name__ == "__main__":
    print("=" * 60)
    print("  IoT-Based Air Quality & Pollution Monitoring Dashboard")
    print("=" * 60)
    run_simulation(cycles=20)
    print("\n✅ Simulation complete. Check outputs/ and data/ folders.")