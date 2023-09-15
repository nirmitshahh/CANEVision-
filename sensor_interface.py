import time
import board
import busio
import adafruit_vl53l0x

class SensorInterface:
    def __init__(self):
        self.sensors = []
        self.i2c = None
        self.initialized = False
        
    def initialize(self):
        """Initialize I2C bus and sensors"""
        try:
            self.i2c = busio.I2C(board.SCL, board.SDA)
            # For now assume single sensor, will expand later
            sensor = adafruit_vl53l0x.VL53L0X(self.i2c)
            self.sensors.append(sensor)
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
        # For now return 8 values (will use multiple sensors or scanning)
        readings = self.read_all_sensors()
        
        # Pad or trim to 8 values
        while len(readings) < 8:
            readings.append(8000)
        readings = readings[:8]
        
        # Normalize to 0-1 range (assuming max range of 8000mm)
        normalized = [min(r / 8000.0, 1.0) for r in readings]
        
        return normalized

