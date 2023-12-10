#!/usr/bin/env python3
"""Test scripts for sensors and motor"""

from sensor_interface import SensorInterface
from motor_control import MotorController
import time
import sys

def test_sensors():
    print("Testing sensor interface...")
    sensor = SensorInterface()
    if not sensor.initialize():
        print("Failed to initialize sensors")
        return False
    
    print("Reading sensors (press Ctrl+C to stop)...")
    try:
        for i in range(10):
            readings = sensor.get_sensor_array()
            print(f"Sensor readings: {readings}")
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    print("Sensor test complete")
    return True

def test_motor():
    print("Testing motor control...")
    motor = MotorController()
    if not motor.initialize():
        print("Failed to initialize motor")
        return False
    
    print("Testing forward motion...")
    motor.set_speed(50)
    time.sleep(2)
    
    print("Testing reverse motion...")
    motor.set_speed(-50)
    time.sleep(2)
    
    print("Stopping...")
    motor.stop()
    motor.cleanup()
    print("Motor test complete")
    return True

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "sensor":
            test_sensors()
        elif sys.argv[1] == "motor":
            test_motor()
        else:
            print("Usage: python3 test.py [sensor|motor]")
    else:
        test_sensors()
        test_motor()

