import turtle
import time

# ========= given code ===============
def drawLine(xFrom, yFrom, xTo, yTo, color):
   global myPen
   myPen.penup()
   myPen.color(color)
   myPen.goto(xFrom, yFrom)
   myPen.pendown()
   myPen.goto(xTo, yTo)
 
def drawCircle(x, y, radius, color):
   global myPen
   myPen.setheading(0)
   myPen.penup()
   myPen.color(color)
   myPen.fillcolor(color)
   myPen.goto(x, y-radius)
   myPen.begin_fill()
   myPen.circle(radius)
   myPen.end_fill()
   myPen.pendown()
 
def drawSquare(x, y, size, color):
   global myPen
   myPen.setheading(0)
   myPen.penup()
   myPen.goto(x,y)
   myPen.color(color)
   myPen.fillcolor(color)
   myPen.pendown()
   myPen.begin_fill()
   myPen.forward(size)
   myPen.left(90)
   myPen.forward(size)
   myPen.left(90)
   myPen.forward(size)
   myPen.left(90)
   myPen.forward(size)
   myPen.end_fill()

myPen = turtle.Turtle()
myPen.shape("arrow")
myPen.speed(500)


drawCircle(-90, 0, 20 , "purple")
#drawCircle(-90, 70, 35, "black")
#drawCircle(-90, -70, 35, "black")
#drawCircle(-160, 0, 35, "black")
#drawCircle(-20, 0, 35, "black")

# ========= given code ===============
time.sleep(10)
