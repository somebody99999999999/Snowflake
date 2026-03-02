from turtle import *
import random
#setup
speed(8)
color('black')
setup(760, 428)
shape('turtle')
# Screen().bgpic(r"67.gif")
penup()

def starpos():
    xaxis = window_width() // 2
    yAxis = window_height() // 2
    posX = random.randint(-xaxis,xaxis)
    posY = random.randint(-yAxis,yAxis)
    goto(posX, posY)

def star(size):
    showturtle()
    pendown()
    twiceSize = size + size
    left(67)
    forward(size)
    left(90)
    forward(size)
    backward(twiceSize)
    forward(size)
    right(90)
    forward(size)
    backward(twiceSize)
    forward(size)
    right(45)
    forward(size)
    backward(twiceSize)
    forward(size)
    left(90)
    forward(size)
    backward(twiceSize)
    hideturtle()
    penup()
    starpos()
    


for i in range(50):
    star(67)

        







done()