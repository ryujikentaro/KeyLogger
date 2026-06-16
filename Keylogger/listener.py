from pynput.mouse import Listener

def display(x,y):
    print("The current position of the mouse is ",(x,y))

with Listener(on_move=display) as l:
    l.join()