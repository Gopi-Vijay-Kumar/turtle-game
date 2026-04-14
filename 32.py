import turtle
t=turtle.Screen()
turtle.penup()
turtle.goto(-200,200)
turtle.write("Controls:\nc:to hide instructions\nup arrow: move front\ndown arrow: move back\nleft arrow: turn left\nright arrow: turn right\n")
turtle.home()
turtle.shape("turtle")
turtle.turtlesize(3)
turtle.color("black")
t.bgcolor("yellow")
def r_right():
    turtle.right(90)
def r_left():
    turtle.left(90)
def m_front():
    turtle.forward(50)
def m_back():
    turtle.backward(50)
def clear_screen():
    turtle.clear()
    turtle.home()
t.onkey(clear_screen, "c")
t.onkey(r_right,"Right")
t.onkey(r_left,"Left")
t.onkey(m_front,"Up")
t.onkey(m_back,"Down")
t.listen()
t.mainloop()