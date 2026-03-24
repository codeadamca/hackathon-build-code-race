from pybricks.hubs import PrimeHub, ThisHub

from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from pybricks.iodevices import XboxController

import umath as math

ROVER_MAX_POWER = 1000

left_motor = Motor(Port.E)
right_motor = Motor(Port.F)

print("Searching for controller...")
hub.light.on(Color.BLUE)
xbox = XboxController()
hub.light.on(Color.GREEN)
print("Connected!")

while True:

    try:
        joystick_left = xbox.joystick_left()
        joystick_right = xbox.joystick_right()
        buttons_pressed = xbox.buttons.pressed()
        triggers = xbox.triggers()

    except OSError:
        joystick_left = [0, 0]
        joystick_right = [0, 0]
        buttons_pressed = []
        triggers = [0, 0]

    # print(triggers)

    left_speed = joystick_left[1] * (-1) / 100
    right_speed = joystick_right[1] * (1) / 100

    if(left_speed < 0.02 and left_speed > -0.02): left_speed = 0
    if(right_speed < 0.02 and right_speed > -0.02): right_speed = 0

    if(left_speed == 0 and right_speed == 0):

        left_speed = triggers[0] * (-1) / 100
        right_speed = triggers[1] * (1) / 100

        if(left_speed < 0.02 and left_speed > -0.02): left_speed = 0
        if(right_speed < 0.02 and right_speed > -0.02): right_speed = 0

    left_motor.run(left_speed * ROVER_MAX_POWER)
    right_motor.run(right_speed * ROVER_MAX_POWER)
