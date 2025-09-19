import turtle
"""def stairs(size, number):
    for i in range(1, number):
        t.forward(size)
        t.right(90)
        t.forward(size)
        t.left(90)
        size = size - 10
        # size -= 10

    t.forward(size)
    t.left(90)

t = turtle.Turtle()
stairs(60, 5)


turtle.done
"""

def square(size):
    for i in range(0,4):
        t.forward(size)
        t.left(90)



def squares(beginning_size, nb):
    for i in range(0, nb):
        size = (i + 1) * beginning_size
        square(size)

t = turtle.Turtle()
squares(10, 10)

turtle.done()