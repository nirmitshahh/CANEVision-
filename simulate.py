#!/usr/bin/env python3
"""Simulation mode for testing without hardware"""

import time
import random
from neat_network import CANENetwork

def simulate_sensors():
    """Generate simulated sensor readings"""
    # Simulate obstacle detection
    readings = [random.uniform(0.3, 1.0) for _ in range(8)]
    
    # Occasionally add close obstacle
    if random.random() < 0.3:
        close_index = random.randint(0, 7)
        readings[close_index] = random.uniform(0.1, 0.3)
    
    return readings

def main():
    print("CANEVision Simulation Mode")
    print("=" * 40)
    
    network = CANENetwork("config_neat.txt")
    
    try:
        network.load_network("trained_network.pkl")
        print("Loaded trained network")
    except FileNotFoundError:
        print("Warning: No trained network found")
        print("Running with untrained network (random behavior)")
        return
    
    print("\nSimulating navigation...")
    print("Press Ctrl+C to stop\n")
    
    try:
        for i in range(100):
            sensor_data = simulate_sensors()
            output = network.predict(sensor_data)
            
            # Display results
            min_dist = min(sensor_data)
            print(f"Step {i+1}: Min distance = {min_dist:.2f}, "
                  f"Output = [{output[0]:.2f}, {output[1]:.2f}]")
            
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nSimulation stopped")

if __name__ == "__main__":
    main()

