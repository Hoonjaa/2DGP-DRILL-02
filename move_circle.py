from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

center_x = 400
center_y = 300
radius = 210
angle = 0

x = 400
y = 90

while(True):
    clear_canvas()
    grass.draw_now(400, 30)
    character.draw_now(x, y)

    x = center_x + radius * math.cos(angle)
    y = center_y + radius * math.sin(angle)
    angle -= 0.01

    delay(0.01)

close_canvas()