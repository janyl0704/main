import turtle
import random


screen = turtle.Screen()
screen.bgcolor("black")


t = turtle.Turtle()
t.color("red")
t.begin_fill()
t.left(140)
t.forward(180)
t.circle(-90, 200)
t.left(120)
t.circle(-90, 200)
t.forward(180)
t.end_fill()
t.hideturtle()


fire = turtle.Turtle()
fire.hideturtle()
fire.speed(0)
fire.color("orange", "yellow")


def draw_flame(x, y):
    fire.penup()
    fire.goto(x, y)
    fire.pendown()
    fire.begin_fill()
    fire.left(random.randint(80, 100))
    for i in range(3):
        fire.forward(random.randint(20, 40))
        fire.right(random.randint(120, 160))
    fire.end_fill()
    fire.setheading(0)


for i in range(30):
    x = random.randint(-80, 80)
    y = random.randint(100, 180)
    draw_flame(x, y)


txt = turtle.Turtle()
txt.hideturtle()
txt.color("white")
txt.penup()
txt.goto(-80, -200)
txt.write("Я тебя люблю УЛАРБЕК❤️", font=("Arial", 24, "bold"))

turtle.done()
