#!/usr/bin/env python3
"""Test script for motor control"""

from motor_control import MotorController
import time

def main():
    print("Testing motor control...")
    
    motor = MotorController()
    
    if not motor.initialize():
        print("Failed to initialize motor")
        return
    
    print("Testing forward motion...")
    motor.set_speed(50)
    time.sleep(2)
    
    print("Testing reverse motion...")
    motor.set_speed(-50)
    time.sleep(2)
    
    print("Stopping...")
    motor.stop()
    
    motor.cleanup()
    print("Test complete")

if __name__ == "__main__":
    main()

