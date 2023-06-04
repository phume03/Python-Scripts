#! /usr/bin/env python
# @author: Phumelela Mdluli
# @date: 05 June 2023
# @name: Parabolic Curve
# @description: this is an improvement on my first attempt to create a program that produces parabolic curve artwork.
# @python version: 3.8
import turtle
import math

print("""Coordinate Geometry: Parabolic Curve""")
jupiter = turtle.Screen()
jupiter.title("Parabolic Curve")
jupiter.setup(width=300, height=300, startx=None, starty=None)
jupiter.mode('logo')

# tics are the total number of origin points, thus lines along a single axis
tics = 10
# step_size translates to the number of pixels between two origin points along an axis
step_size = 20

# Create a turtle
tataruga = turtle.Turtle()
tataruga.hideturtle()
tataruga.color("black")
#tataruga.delay(5)

# Draw Quadrant positive-x positive-y
for tic in range(0, tics+1):
    xA = 0
    yA = (tics - tic) * step_size
    xB = tic * step_size
    yB = 0
    tataruga.penup()
    tataruga.goto(xA, yA)
    tataruga.pendown()
    tataruga.goto(xB, yB)
 
# Draw Quadrant positive-x negative-y
for tic in range(0, tics+1):
    xA = (tics - tic) * step_size
    yA = 0
    xB = 0
    yB = tic * step_size * - 1
    tataruga.penup()
    tataruga.goto(xA, yA)
    tataruga.pendown()
    tataruga.goto(xB, yB)
 
# Draw Quadrant negative-x negative-y
for tic in range(0, tics+1):
    xA = 0
    yA = (tics - tic) * step_size * -1
    xB = tic * step_size * -1
    yB = 0
    tataruga.penup()
    tataruga.goto(xA, yA)
    tataruga.pendown()
    tataruga.goto(xB, yB)

# Draw Quadrant negative-x positive-y 
for tic in range(0, tics+1):
    xA = (tics - tic) * step_size * -1
    yA = 0
    xB = 0
    yB = tic * step_size
    tataruga.penup()
    tataruga.goto(xA, yA)
    tataruga.pendown()
    tataruga.goto(xB, yB)

jupiter.exitonclick()

"""
global directions, step_divisions
directions = ["E","S","W","N"] # offset by 90 from north, N

def drawAxis(pen):
  width = pen.window_width()
  height = pen.window_height()
  
  for x in directions:
    pen.penup()
    pen.goto(0,0)
    pen.pendown()
    index_of_x = directions.index(x)
    sector = index_of_x + 1
    angle = 90*(sector)
    pen.setheading(angle)
    if (sector%2 == 0):
      pen.forward(height/2)
    else:
      pen.forward(width/2)
  return None

def basicLines(pen):
  width = pen.window_width()
  height = pen.window_height()
  lines = width/step_divisions
  degree_step = int(90/lines)
  height_step = height/lines
  width_step = width/lines
  offset = 135
  pen.penup()
  for x in directions:
    sector = directions.index(x)+1
    angle = (90*sector)+offset
    if (sector%2 ==1 ):
      x_width = ((width/2)*((sector-2)*-1))
      y_height = 0
    else:
      x_width = 0
      y_height = ((height/2)*(sector-3))
    for y in range(0, lines+1):
      pen.goto(x_width,y_height)
      pen.setheading(angle)
      pen.pendown()
      if (sector%2 == 1):
        y1 = 0
        if (y <= lines/2):
          y1 = (height/2)-(height_step*y)      
        else:
          y1 = (height/2)-(height_step*(lines-y))
        sq_height = math.pow(y1,2)
        sq_width = math.pow((width/2),2)
      else:  
        x1 = 0
        if (y <= lines/2):
          x1 = (width/2)-(width_step*y) 
        else:
          x1 = (width/2)-(width_step*(lines-y))
        sq_height = math.pow((height/2),2)
        sq_width = math.pow(x1,2)
     
      movement = math.sqrt(sq_height+sq_width)
      pen.forward(movement)
      pen.penup()
      angle = angle + degree_step
      pass
    pass
  return None
"""

