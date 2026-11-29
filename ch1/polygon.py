import turtle

def polygon(t, sides, size):
    for i in range(sides):
        t.forward(size)
        t.left(360 / sides)

t = turtle.Turtle()
# polygon(t, 5, 80)
t.pensize(5)
t.speed(0)
t.pencolor("blue")
t.fillcolor("red")
t.begin_fill()
polygon(t, 4, 100)
t.end_fill()

end = input("0.01")

