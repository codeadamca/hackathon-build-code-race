from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

from pybricks.pupdevices import ColorLightMatrix
from pybricks.iodevices import XboxController

ONE = [
    [0,0,0,0,0],
    [0,0,0,0,100],
    [100,100,100,100,100],
    [0,100,0,0,100],
    [0,0,0,0,0],
]

TWO = [
    [0,0,0,0,0],
    [100,100,100,0,100],
    [100,0,100,0,100],
    [100,0,100,100,100],
    [0,0,0,0,0],
]

THREE = [
    [0,0,0,0,0],
    [100,100,100,100,100],
    [100,0,100,0,100],
    [100,0,100,0,100],
    [0,0,0,0,0],
]

GO = [
    [0,0,100,0,0],
    [0,100,100,100,100],
    [100,100,100,100,100],
    [0,100,100,100,100],
    [0,0,100,0,0],
]

FINISH = [
    [100,0,100,0,100],
    [0,100,0,100,0],
    [100,0,100,0,100],
    [0,100,0,100,0],
    [100,0,100,0,100],
]

hub = PrimeHub()

print("Searching for controller...")
hub.light.on(Color.BLUE)
xbox = XboxController()
hub.light.on(Color.GREEN)
print("Connected!")

led_1 = ColorLightMatrix(Port.B)
led_2 = ColorLightMatrix(Port.A)
led_3 = ColorLightMatrix(Port.C)
led_4 = ColorLightMatrix(Port.E)

distance = UltrasonicSensor(Port.F)

def start():

    led_1.off()
    led_2.off()
    led_3.off()
    led_4.off()

    led_1.on(Color.RED)
    hub.light.on(Color.RED)
    hub.display.icon(ONE)
    hub.speaker.beep(880,150)
    wait(850)

    led_2.on(Color.RED)
    hub.display.icon(TWO)
    hub.speaker.beep(880,150)
    wait(850)

    led_3.on(Color.RED)
    hub.display.icon(THREE)
    hub.speaker.beep(880,150)
    wait(850)

    led_1.on(Color.GREEN)
    led_2.on(Color.GREEN)
    led_3.on(Color.GREEN)
    led_4.on(Color.GREEN)
    hub.light.on(Color.GREEN)
    hub.display.icon(GO)
    hub.speaker.beep(1200, 1000)

def lap():

    led_1.on(Color.ORANGE)
    led_2.on(Color.ORANGE)
    led_3.on(Color.ORANGE)
    led_4.on(Color.ORANGE)
    hub.light.on(Color.ORANGE)

    hub.speaker.beep(880,150)

    hub.speaker.beep(700,150)

    led_1.on(Color.GREEN)
    led_2.on(Color.GREEN)
    led_3.on(Color.GREEN)
    led_4.on(Color.GREEN)
    hub.light.on(Color.GREEN)

def finish():

    led_1.on(Color.BLUE)
    led_2.on(Color.BLUE)
    led_3.on(Color.BLUE)
    led_4.on(Color.BLUE)
    hub.light.on(Color.BLUE)

    hub.speaker.beep(1200, 1000)


counter = 1

while True:

    try:
        buttons_pressed = xbox.buttons.pressed()

    except OSError:
        buttons_pressed = []

    if Button.A in buttons_pressed:

        start()
        
    if Button.B in buttons_pressed:

        finish()

    if Button.X in buttons_pressed:

        lap()

    if(distance.distance() < 550):

        lap()

    wait(10)



