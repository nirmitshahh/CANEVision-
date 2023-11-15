import time
import csv
from datetime import datetime

class DataLogger:
    def __init__(self, filename=None):
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"log_{timestamp}.csv"
        
        self.filename = filename
        self.file = None
        self.writer = None
        self.logging = False
        
    def start_logging(self):
        """Start logging to file"""
        try:
            self.file = open(self.filename, 'w', newline='')
            self.writer = csv.writer(self.file)
            self.writer.writerow(['timestamp', 'sensor1', 'sensor2', 'sensor3', 'sensor4', 
                                 'sensor5', 'sensor6', 'sensor7', 'sensor8', 
                                 'output1', 'output2', 'motor_speed'])
            self.logging = True
            print(f"Logging started: {self.filename}")
        except Exception as e:
            print(f"Error starting logger: {e}")
            self.logging = False
    
    def log(self, sensor_data, network_output, motor_speed):
        """Log one data point"""
        if not self.logging or self.writer is None:
            return
        
        timestamp = time.time()
        row = [timestamp] + sensor_data + list(network_output) + [motor_speed]
        self.writer.writerow(row)
    
    def stop_logging(self):
        """Stop logging and close file"""
        if self.file:
            self.file.close()
            self.file = None
            self.writer = None
            self.logging = False
            print("Logging stopped")

