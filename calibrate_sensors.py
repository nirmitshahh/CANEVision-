#!/usr/bin/env python3
"""Calibration script for sensors"""

from sensor_interface import SensorInterface
import time
import statistics

def calibrate_sensor(sensor, num_readings=50):
    """Calibrate a single sensor"""
    readings = []
    
    print(f"Calibrating sensor... (taking {num_readings} readings)")
    for i in range(num_readings):
        reading = sensor.read_distance(0)
        if reading is not None:
            readings.append(reading)
        time.sleep(0.1)
        if (i + 1) % 10 == 0:
            print(f"  {i + 1}/{num_readings} readings taken...")
    
    if len(readings) == 0:
        print("Error: No valid readings")
        return None
    
    mean = statistics.mean(readings)
    stdev = statistics.stdev(readings) if len(readings) > 1 else 0
    
    print(f"\nCalibration results:")
    print(f"  Mean: {mean:.2f} mm")
    print(f"  Std Dev: {stdev:.2f} mm")
    print(f"  Min: {min(readings)} mm")
    print(f"  Max: {max(readings)} mm")
    
    return {
        'mean': mean,
        'stdev': stdev,
        'min': min(readings),
        'max': max(readings)
    }

def main():
    print("Sensor Calibration Tool")
    print("=" * 40)
    
    sensor = SensorInterface()
    
    if not sensor.initialize():
        print("Failed to initialize sensors")
        return
    
    print("\nPlace sensor in open area (no obstacles)")
    input("Press Enter when ready...")
    
    calibration = calibrate_sensor(sensor)
    
    if calibration:
        print("\nCalibration complete!")
        print("Use these values to adjust sensor thresholds if needed")

if __name__ == "__main__":
    main()

