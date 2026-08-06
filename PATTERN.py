from turtle import *
from colorsys import hsv_to_rgb

# Make sure turtle uses 0..1 color range
colormode(1.0)

# Window and Turtle Setup
bgcolor('black')
speed(0)
pensize(2)
hideturtle()
tracer(0, 0)          # turn off animation for much faster drawing
setposition(50, -50)

h = 0.0  # Initial hue value for rainbow gradient

# Drawing the Pattern
for i in range(120):
    for j in range(4):
        pencolor(hsv_to_rgb(h, 1, 1))  # Convert HSV to valid RGB (0..1)
        h = (h + 0.003) % 1.0          # wrap hue to keep it in [0,1)
        circle(40 + j * 5, 90)
        forward(250)
        left(90)
    right(10)  # rotate canvas 10 degrees after each 4-sided frame

update()  # show the batched drawing
done()
