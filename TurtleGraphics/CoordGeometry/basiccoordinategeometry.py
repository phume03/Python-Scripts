import turtle
import math

print("""Coordinate Geometry: Parabolic Curve""")
window = turtle.Screen()
window.title("Parabolic Curve")
window.setup(width=300, height=300, startx=None, starty=None)
window.mode('logo')


global directions, step_divisions
directions = ["E","S","W","N"] # offset by 90 from north, N
step_divisions = 10

turtle.hideturtle()
#window.exitonclick()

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

drawAxis(turtle)
#basicLines(turtle)
window.exitonclick()
