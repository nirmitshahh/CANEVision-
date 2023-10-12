import numpy as np

def normalize_distance(distance, max_range=8000):
    """Normalize distance reading to 0-1 range"""
    return min(distance / max_range, 1.0)

def denormalize_output(output, max_speed=100):
    """Convert normalized network output to motor speed"""
    return output * max_speed

def calculate_turn_direction(sensor_readings):
    """Calculate which direction to turn based on sensor readings"""
    left_side = sum(sensor_readings[:4])
    right_side = sum(sensor_readings[4:])
    
    if left_side > right_side:
        return "right"
    elif right_side > left_side:
        return "left"
    else:
        return "straight"

def check_obstacle_ahead(sensor_readings, threshold=0.3):
    """Check if there's an obstacle directly ahead"""
    front_sensors = sensor_readings[3:5]  # Middle sensors
    return any(r < threshold for r in front_sensors)

def calculate_safe_speed(sensor_readings, base_speed=50):
    """Calculate safe speed based on closest obstacle"""
    min_distance = min(sensor_readings)
    
    if min_distance < 0.2:
        return 0  # Stop
    elif min_distance < 0.4:
        return base_speed * 0.5  # Slow down
    else:
        return base_speed  # Normal speed

