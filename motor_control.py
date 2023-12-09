import RPi.GPIO as GPIO
import time
from config import MOTOR_PIN1, MOTOR_PIN2, MOTOR_ENABLE_PIN, MOTOR_MAX_SPEED

class MotorController:
    def __init__(self, pin1=None, pin2=None, enable_pin=None):
        self.pin1 = pin1 if pin1 else MOTOR_PIN1
        self.pin2 = pin2 if pin2 else MOTOR_PIN2
        self.enable_pin = enable_pin if enable_pin else MOTOR_ENABLE_PIN
        self.max_speed = MOTOR_MAX_SPEED
        self.initialized = False
        
    def initialize(self):
        """Initialize GPIO pins for motor control"""
        try:
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(self.pin1, GPIO.OUT)
            GPIO.setup(self.pin2, GPIO.OUT)
            GPIO.setup(self.enable_pin, GPIO.OUT)
            
            self.pwm = GPIO.PWM(self.enable_pin, 1000)
            self.pwm.start(0)
            self.initialized = True
            return True
        except Exception as e:
            print(f"Error initializing motor: {e}")
            return False
    
    def set_speed(self, speed):
        """Set motor speed from -max_speed to max_speed"""
        if not self.initialized:
            return False
        
        # Clamp speed
        speed = max(-self.max_speed, min(self.max_speed, speed))
        
        if speed > 0:
            GPIO.output(self.pin1, GPIO.HIGH)
            GPIO.output(self.pin2, GPIO.LOW)
        elif speed < 0:
            GPIO.output(self.pin1, GPIO.LOW)
            GPIO.output(self.pin2, GPIO.HIGH)
        else:
            GPIO.output(self.pin1, GPIO.LOW)
            GPIO.output(self.pin2, GPIO.LOW)
        
        self.pwm.ChangeDutyCycle(abs(speed))
        return True
    
    def stop(self):
        """Stop the motor"""
        if self.initialized:
            self.set_speed(0)
    
    def cleanup(self):
        """Cleanup GPIO"""
        if self.initialized:
            self.stop()
            self.pwm.stop()
            GPIO.cleanup()
            self.initialized = False

