import time
import sys
import os
from neat_network import CANENetwork
from sensor_interface import SensorInterface
from motor_control import MotorController
from utils import calculate_safe_speed
from safety_monitor import SafetyMonitor
from logger import DataLogger
from config import NETWORK_CONFIG_PATH, TRAINED_NETWORK_PATH, SENSOR_UPDATE_RATE

def main():
    print("Initializing CANEVision...")
    
    # Initialize components
    sensor = SensorInterface()
    motor = MotorController()
    network = CANENetwork(NETWORK_CONFIG_PATH)
    safety = SafetyMonitor()
    logger = DataLogger()
    
    # Initialize hardware
    if not sensor.initialize():
        print("Failed to initialize sensors")
        return
    
    if not motor.initialize():
        print("Failed to initialize motor")
        return
    
    # Load trained network
    try:
        network.load_network(TRAINED_NETWORK_PATH)
        print("Loaded trained network")
    except FileNotFoundError:
        print(f"Error: {TRAINED_NETWORK_PATH} not found")
        print("Please train the network first using train_neat.py")
        return
    
    # Start logging
    logger.start_logging()
    
    print("Starting navigation loop...")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            # Read sensors
            sensor_data = sensor.get_sensor_array()
            
            # Check safety first
            if safety.should_stop(sensor_data):
                motor.stop()
                warning = safety.get_warning(sensor_data)
                if warning:
                    print(warning)
                time.sleep(0.1)
                continue
            
            # Get network prediction
            output = network.predict(sensor_data)
            
            # Convert output to motor control
            # Output is 2 values representing left/right motor speeds
            # Network outputs are 0-1, convert to -100 to 100 range
            left_speed = (output[0] - 0.5) * 200
            right_speed = (output[1] - 0.5) * 200
            
            # Calculate differential steering for turning
            avg_speed = (left_speed + right_speed) / 2
            turn_bias = (left_speed - right_speed) / 2
            
            # Apply safety speed limiting
            safe_speed = calculate_safe_speed(sensor_data, avg_speed)
            
            motor.set_speed(safe_speed)
            
            # Log data
            logger.log(sensor_data, output, safe_speed)
            
            # Check for warnings
            warning = safety.get_warning(sensor_data)
            if warning:
                print(warning)
            
            time.sleep(1.0 / SENSOR_UPDATE_RATE)
            
    except KeyboardInterrupt:
        print("\nStopping...")
        motor.stop()
        logger.stop_logging()
        motor.cleanup()
    except Exception as e:
        print(f"Error: {e}")
        motor.stop()
        logger.stop_logging()
        motor.cleanup()

if __name__ == "__main__":
    main()

