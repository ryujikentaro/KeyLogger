from pynput.mouse import Controller
from pynput.keyboard import Controller

def mouseControl():
    mouse = Controller()
    mouse.position = (500,900)

mouseControl()


def keyboardControl():
    keyboard = Controller()
    keyboard.type("Rascal, what are you up to now??")

keyboardControl()