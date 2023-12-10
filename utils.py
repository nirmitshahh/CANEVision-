import time
import csv
from datetime import datetime
from config import EMERGENCY_STOP_THRESHOLD, WARNING_THRESHOLD

# Safety monitoring functions
class SafetyMonitor:
    def __init__(self):
        self.emergency_stop_threshold = EMERGENCY_STOP_THRESHOLD
        self.warning_threshold = WARNING_THRESHOLD
        self.last_warning_time = 0
        self.warning_cooldown = 1.0
        
    def check_safety(self, sensor_readings):
        min_distance = min(sensor_readings)
        if min_distance < self.emergency_stop_threshold:
            return "EMERGENCY_STOP"
        elif min_distance < self.warning_threshold:
            return "WARNING"
        else:
            return "SAFE"
    
    def should_stop(self, sensor_readings):
        return self.check_safety(sensor_readings) == "EMERGENCY_STOP"
    
    def get_warning(self, sensor_readings):
        status = self.check_safety(sensor_readings)
        current_time = time.time()
        if status == "WARNING" and (current_time - self.last_warning_time) > self.warning_cooldown:
            self.last_warning_time = current_time
            return "Obstacle detected nearby"
        elif status == "EMERGENCY_STOP":
            return "EMERGENCY: Obstacle too close!"
        return None

# Data logging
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
        try:
            self.file = open(self.filename, 'w', newline='')
            self.writer = csv.writer(self.file)
            self.writer.writerow(['timestamp', 'sensor1', 'sensor2', 'sensor3', 'sensor4', 
                                 'sensor5', 'sensor6', 'sensor7', 'sensor8', 
                                 'output1', 'output2', 'motor_speed'])
            self.logging = True
        except Exception as e:
            print(f"Error starting logger: {e}")
            self.logging = False
    
    def log(self, sensor_data, network_output, motor_speed):
        if not self.logging or self.writer is None:
            return
        timestamp = time.time()
        row = [timestamp] + sensor_data + list(network_output) + [motor_speed]
        self.writer.writerow(row)
    
    def stop_logging(self):
        if self.file:
            self.file.close()
            self.file = None
            self.writer = None
            self.logging = False

# Utility functions
def calculate_safe_speed(sensor_readings, base_speed=50):
    min_distance = min(sensor_readings)
    if min_distance < 0.2:
        return 0
    elif min_distance < 0.4:
        return base_speed * 0.5
    else:
        return base_speed
