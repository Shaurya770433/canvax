import turtle

turtle.Screen().bgcolor("yellow")
a= turtle.Screen()
a.setup(700,500)

board1 = turtle.Turtle()
board1.hideturtle()

for i in range(6): 
    board1.forward(100)
    board1.left(60)

board2 = turtle.Turtle()
board2.hideturtle()

for i in range(4): 
    board1.forward(100)
    board1.left(90)

board3 = turtle.Turtle()
board3.hideturtle()

board3.forward(100)

board3.left(120)
board3.forward(100)

board3.left(120)
board3.forward(100)

turtle.done()
    