import time
import csv
import os
from sensor_interface import SensorInterface
from motor_control import MotorController
from config import TRAINING_DATA_FILE

class DataCollector:
    def __init__(self):
        self.sensor = SensorInterface()
        self.motor = MotorController()
        self.data = []
        
    def initialize(self):
        """Initialize hardware"""
        return self.sensor.initialize() and self.motor.initialize()
    
    def collect_sample(self, manual_control):
        """Collect one training sample"""
        sensor_data = self.sensor.get_sensor_array()
        
        # manual_control should be tuple (left_speed, right_speed)
        sample = {
            'inputs': sensor_data,
            'outputs': manual_control
        }
        
        self.data.append(sample)
        return sample
    
    def save_data(self, filename=None):
        """Save collected data to CSV"""
        if filename is None:
            filename = TRAINING_DATA_FILE
        
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['input1', 'input2', 'input3', 'input4', 'input5', 'input6', 'input7', 'input8',
                           'output1', 'output2'])
            
            for sample in self.data:
                row = sample['inputs'] + sample['outputs']
                writer.writerow(row)
        
        print(f"Saved {len(self.data)} samples to {filename}")
    
    def load_data(self, filename):
        """Load training data from CSV"""
        data = []
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            next(reader)  # Skip header
            
            for row in reader:
                inputs = [float(x) for x in row[:8]]
                outputs = [float(x) for x in row[8:]]
                data.append((inputs, outputs))
        
        return data

