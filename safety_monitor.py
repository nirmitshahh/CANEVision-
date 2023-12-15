import time
from config import EMERGENCY_STOP_THRESHOLD, WARNING_THRESHOLD

class SafetyMonitor:
    def __init__(self):
        self.emergency_stop_threshold = EMERGENCY_STOP_THRESHOLD
        self.warning_threshold = WARNING_THRESHOLD
        self.last_warning_time = 0
        self.warning_cooldown = 1.0  # seconds
        
    def check_safety(self, sensor_readings):
        """Check if current sensor readings are safe"""
        min_distance = min(sensor_readings)
        
        if min_distance < self.emergency_stop_threshold:
            return "EMERGENCY_STOP"
        elif min_distance < self.warning_threshold:
            return "WARNING"
        else:
            return "SAFE"
    
    def should_stop(self, sensor_readings):
        """Determine if we should stop immediately"""
        return self.check_safety(sensor_readings) == "EMERGENCY_STOP"
    
    def get_warning(self, sensor_readings):
        """Get warning message if needed"""
        status = self.check_safety(sensor_readings)
        current_time = time.time()
        
        if status == "WARNING" and (current_time - self.last_warning_time) > self.warning_cooldown:
            self.last_warning_time = current_time
            return "Obstacle detected nearby"
        elif status == "EMERGENCY_STOP":
            return "EMERGENCY: Obstacle too close!"
        
        return None

