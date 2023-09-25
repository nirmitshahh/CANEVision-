import time
import sys
from neat_network import CANENetwork
from sensor_interface import SensorInterface
from motor_control import MotorController

def main():
    print("Initializing CANEVision...")
    
    # Initialize components
    sensor = SensorInterface()
    motor = MotorController()
    network = CANENetwork("config_neat.txt")
    
    # Initialize hardware
    if not sensor.initialize():
        print("Failed to initialize sensors")
        return
    
    if not motor.initialize():
        print("Failed to initialize motor")
        return
    
    # Load trained network
    try:
        network.load_network("trained_network.pkl")
        print("Loaded trained network")
    except FileNotFoundError:
        print("No trained network found, using random network")
        # Would need to create a default network here
        return
    
    print("Starting navigation loop...")
    
    try:
        while True:
            # Read sensors
            sensor_data = sensor.get_sensor_array()
            
            # Get network prediction
            output = network.predict(sensor_data)
            
            # Convert output to motor control
            # Output is 2 values, convert to motor speed
            left_speed = output[0] * 100
            right_speed = output[1] * 100
            
            # For now just use average speed
            avg_speed = (left_speed + right_speed) / 2
            
            motor.set_speed(avg_speed)
            
            time.sleep(0.1)  # 10Hz update rate
            
    except KeyboardInterrupt:
        print("\nStopping...")
        motor.stop()
        motor.cleanup()

if __name__ == "__main__":
    main()

