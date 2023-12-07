import time
import board
import busio
import adafruit_vl53l0x
from config import SENSOR_MAX_RANGE, NUM_SENSORS

class SensorInterface:
    def __init__(self, num_sensors=None):
        self.sensors = []
        self.i2c = None
        self.initialized = False
        self.num_sensors = num_sensors if num_sensors else NUM_SENSORS
        self.max_range = SENSOR_MAX_RANGE
        
    def initialize(self):
        """Initialize I2C bus and sensors"""
        try:
            self.i2c = busio.I2C(board.SCL, board.SDA)
            # Initialize multiple sensors if needed
            for i in range(self.num_sensors):
                try:
                    sensor = adafruit_vl53l0x.VL53L0X(self.i2c)
                    self.sensors.append(sensor)
                except Exception as e:
                    print(f"Warning: Could not initialize sensor {i}: {e}")
            
            if len(self.sensors) == 0:
                return False
                
            self.initialized = True
            return True
        except Exception as e:
            print(f"Error initializing sensors: {e}")
            return False
    
    def read_distance(self, sensor_index=0):
        """Read distance from sensor in mm"""
        if not self.initialized:
            return None
        
        try:
            distance = self.sensors[sensor_index].range
            return distance
        except Exception as e:
            print(f"Error reading sensor {sensor_index}: {e}")
            return None
    
    def read_all_sensors(self):
        """Read all sensors and return as array"""
        readings = []
        for i in range(len(self.sensors)):
            dist = self.read_distance(i)
            if dist is None:
                dist = 8000  # max range
            readings.append(dist)
        return readings
    
    def get_sensor_array(self):
        """Get sensor readings formatted for neural network input"""
        # Use scanning pattern to get 8 readings
        readings = []
        
        # If we have multiple sensors, use them directly
        if len(self.sensors) >= 8:
            readings = self.read_all_sensors()[:8]
        else:
            # Use single sensor with scanning or duplicate readings
            base_reading = self.read_distance(0)
            if base_reading is None:
                base_reading = 8000
            
            # Create 8 readings with slight variations (simulating scanning)
            for i in range(8):
                # Add small random variation to simulate scanning
                variation = base_reading * (1.0 + (i - 4) * 0.05)
                readings.append(variation)
        
        # Normalize to 0-1 range
        # Invert so closer = higher value (more important)
        normalized = [1.0 - min(r / self.max_range, 1.0) for r in readings]
        
        return normalized

