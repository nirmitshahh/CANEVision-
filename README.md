# CANEVision

Smart navigation system for visually impaired individuals using a walking cane. Uses LIDAR sensors and a NEAT neural network to detect obstacles and control motorized cane movement for safer navigation.

## Hardware

- Raspberry Pi 4
- VL53L0X LIDAR distance sensor
- DC motor with H-bridge controller
- Connect sensor via I2C (SDA to GPIO 2, SCL to GPIO 3)
- Connect motor to GPIO 18, 19, and 13

## Setup

```bash
pip install -r requirements.txt
```

Enable I2C on Raspberry Pi:
```bash
sudo raspi-config
```

## Usage

Train the neural network:
```bash
python3 train_neat.py
```

Evaluate trained network:
```bash
python3 train_neat.py eval
```

Run the system:
```bash
python3 main.py
```

Test components:
```bash
python3 test.py sensor
python3 test.py motor
```

## How it works

LIDAR sensors read distances in 8 directions. The trained NEAT network processes this data and outputs motor control signals to move the cane away from obstacles. Safety monitoring ensures emergency stops when objects are too close.
