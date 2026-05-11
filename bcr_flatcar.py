from pybricks.hubs import PrimeHub, ThisHub

from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

from pybricks.iodevices import XboxController

import umath as math

# ==========================================
# CONSTANTS
# ==========================================

ROVER_MAX_ANGLE = 40
ROVER_MAX_POWER = 100

# ==========================================
# HUB
# ==========================================

hub = PrimeHub()

# Motor A is your steering motor
steering_motor = Motor(Port.C)
steering_motor.run_until_stalled(200, Stop.HOLD, 50)
steering_motor.run_angle(200, -42, Stop.HOLD)
steering_motor.reset_angle(0)

# Motor B is your drive motor (back wheels)
left_motor = Motor(Port.A)
right_motor = Motor(Port.E)

# Connect to the Xbox Controller
print("Searching for controller...")
hub.light.on(Color.BLUE)
xbox = XboxController()
hub.light.on(Color.GREEN)
print("Connected!")

while True:

    # ==========================================
    # FETCH JOYSTICK DATA ONCE

    try:
        joystick_left = xbox.joystick_left()
        joystick_right = xbox.joystick_right()
        buttons_pressed = xbox.buttons.pressed()

    except OSError:
        joystick_left = [0, 0]
        joystick_right = [0, 0]
        buttons_pressed = []

    # ==========================================
    # DRIVING

    drive_speed = joystick_left[1] * (1) / 100
    
    steer_speed = joystick_right[0] * (-1)
    steer_speed = (steer_speed / 100) * ROVER_MAX_ANGLE
    
    if abs(drive_speed) < 0.2:
        drive_speed = 0
        
    if drive_speed < 0:
        hub.light.on(Color.GREEN)
    elif drive_speed > 0:
        hub.light.on(Color.RED)
    else:
        hub.light.on(Color.BLUE)

    if abs(steer_speed) < 5:
        steer_speed = 0

    left_motor.dc(drive_speed * ROVER_MAX_POWER)
    right_motor.dc(- drive_speed * ROVER_MAX_POWER)
    steering_motor.track_target(- steer_speed)