#!/usr/bin/env python3
"""Test script for sensor interface"""

from sensor_interface import SensorInterface
import time

def main():
    print("Testing sensor interface...")
    
    sensor = SensorInterface()
    
    if not sensor.initialize():
        print("Failed to initialize sensors")
        return
    
    print("Reading sensors (press Ctrl+C to stop)...")
    
    try:
        while True:
            readings = sensor.get_sensor_array()
            print(f"Sensor readings: {readings}")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nTest complete")

if __name__ == "__main__":
    main()

