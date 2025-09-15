from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 400
y = 90
dir = 'right'
while(True):
    clear_canvas()
    grass.draw_now(400, 30)
    character.draw_now(x, y)

    if dir == 'right':
        x += 2
        if x > 750: dir = 'up'
    elif dir == 'up':
        y += 2
        if y > 550: dir = 'left'
    elif dir == 'left':
        x -= 2
        if x < 50: dir = 'down'
    elif dir == 'down':
        y -= 2
        if y < 90: dir = 'right'

    delay(0.01)


close_canvas()
